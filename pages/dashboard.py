import streamlit as st
import json
import config
from database import save_chat_session, get_recent_chats
from utils.helper import inject_styles
from utils.pdf_report import create_code_report_pdf
from agents.prompt_agent import PromptUnderstandingAgent
from agents.code_generation_agent import CodeGenerationAgent
from agents.explanation_agent import CodeExplanationAgent

def render_dashboard():
    """Renders the main Streamlit Dashboard UI for CodePilot AI."""
    inject_styles("styles/style.css")

    # Session State Initialization
    if 'prompt_agent_res' not in st.session_state:
        st.session_state.prompt_agent_res = None
    if 'code_agent_res' not in st.session_state:
        st.session_state.code_agent_res = None
    if 'explain_agent_res' not in st.session_state:
        st.session_state.explain_agent_res = None
    if 'generated_prompt' not in st.session_state:
        st.session_state.generated_prompt = None
    if 'generated_language' not in st.session_state:
        st.session_state.generated_language = None
    if 'generated_difficulty' not in st.session_state:
        st.session_state.generated_difficulty = None

    # ------------------- SIDEBAR -------------------
    with st.sidebar:
        st.markdown("""
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 20px;">
            <div style="width: 34px; height: 34px; background: linear-gradient(135deg, #2563EB, #7C3AED); border-radius: 8px; display: flex; align-items: center; justify-content: center; font-weight: 800; color: white;">⚡</div>
            <span style="font-weight: 800; font-size: 18px; color: white;">CodePilot <span class="gradient-text">AI</span></span>
        </div>
        """, unsafe_allow_html=True)

        if st.button("➕ New Chat", key="btn_sidebar_new_chat"):
            st.session_state.prompt_agent_res = None
            st.session_state.code_agent_res = None
            st.session_state.explain_agent_res = None
            st.session_state.generated_prompt = None
            st.session_state.generated_language = None
            st.session_state.generated_difficulty = None
            st.rerun()

        st.markdown("<hr style='border: none; height: 1px; background: rgba(255,255,255,0.08); margin: 16px 0;'/>", unsafe_allow_html=True)

        # Settings Expander
        with st.expander("⚙️ Settings & API Config", expanded=False):
            api_key_input = st.text_input(
                "Gemini API Key",
                type="password",
                value=st.session_state.get('user_gemini_key', config.GEMINI_API_KEY),
                key="input_gemini_key",
                help="Enter Google Gemini API Key for live AI responses."
            )
            if api_key_input:
                st.session_state.user_gemini_key = api_key_input

            st.caption("Database Connection: MySQL (Auto-fallback to SQLite)")

        # History Section
        st.markdown("<div style='font-size: 13px; font-weight: 700; color: #94A3B8; margin-bottom: 8px;'>📜 Recent Sessions</div>", unsafe_allow_html=True)
        recent = get_recent_chats(limit=5)
        if recent:
            for item in recent:
                p_short = item['prompt'][:26] + "..." if len(item['prompt']) > 26 else item['prompt']
                if st.button(f"💬 {p_short}", key=f"hist_{item['id']}"):
                    st.toast(f"Loaded: {item['prompt']}", icon="ℹ️")
        else:
            st.caption("No saved chat history yet.")

        st.markdown("<hr style='border: none; height: 1px; background: rgba(255,255,255,0.08); margin: 16px 0;'/>", unsafe_allow_html=True)

        # Saved Codes & About
        with st.expander("⭐ Saved Codes", expanded=False):
            st.caption("Bookmark code snippets during session.")

        with st.expander("ℹ️ About CodePilot AI", expanded=False):
            st.markdown("""
            **CodePilot AI v2.5**
            Multi-Agent AI Coding Assistant built with Python, Streamlit, and Google Gemini.
            Designed for ChatGPT, Cursor AI, & Copilot level speed.
            """)

    # ------------------- TOP HEADER -------------------
    st.markdown(f"""
    <div class="glass-card" style="margin-bottom: 24px;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div style="display: flex; align-items: center; gap: 14px;">
                <div style="width: 44px; height: 44px; background: linear-gradient(135deg, #2563EB, #7C3AED); border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 24px; color: white; box-shadow: 0 0 20px rgba(124,58,237,0.4);">⚡</div>
                <div>
                    <h1 style="font-size: 26px; font-weight: 800; margin: 0; color: #FFFFFF;">
                        CodePilot <span class="gradient-text">AI</span>
                    </h1>
                    <p style="color: #94A3B8; font-size: 14px; margin: 2px 0 0 0;">
                        {config.APP_SUBTITLE}
                    </p>
                </div>
            </div>
            <div style="display: flex; gap: 8px;">
                <span class="badge-purple">3 AI Agents Active</span>
                <span class="badge-blue">Gemini Engine</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ------------------- MAIN PROMPT INPUT AREA -------------------
    col_prompt, col_controls = st.columns([3, 1])

    with col_controls:
        selected_lang = st.selectbox("Programming Language", config.SUPPORTED_LANGUAGES, index=0, key="dash_lang")
        selected_diff = st.selectbox("Difficulty Level", config.DIFFICULTY_LEVELS, index=1, key="dash_diff")

    with col_prompt:
        user_prompt = st.text_area(
            "Enter your programming question or algorithm request...",
            placeholder="e.g. Write a high-performance Fibonacci series generator handling edge cases and large input values.",
            height=120,
            key="dash_prompt"
        )
        generate_btn = st.button("⚡ Generate with Multi-Agent AI", key="btn_dash_generate")

    # ------------------- MULTI-AGENT EXECUTION PIPELINE -------------------
    if generate_btn and user_prompt.strip():
        gemini_key = st.session_state.get('user_gemini_key', config.GEMINI_API_KEY)

        with st.status("🚀 Running Multi-Agent AI Pipeline...", expanded=True) as status:
            # Step 1: Prompt Understanding Agent
            st.write("🤖 **Agent 1**: Prompt Understanding Agent analyzing request...")
            agent1 = PromptUnderstandingAgent(api_key=gemini_key)
            a1_res = agent1.process(user_prompt, selected_lang, selected_diff)
            st.session_state.prompt_agent_res = a1_res

            # Step 2: Code Generation Agent
            st.write("⚡ **Agent 2**: Code Generation Agent writing production code...")
            agent2 = CodeGenerationAgent(api_key=gemini_key)
            a2_res = agent2.process(a1_res)
            st.session_state.code_agent_res = a2_res

            # Step 3: Code Explanation Agent
            st.write("💡 **Agent 3**: Code Explanation Agent analyzing logic & dry run...")
            agent3 = CodeExplanationAgent(api_key=gemini_key)
            a3_res = agent3.process(a2_res, user_prompt)
            st.session_state.explain_agent_res = a3_res
            st.session_state.generated_prompt = user_prompt
            st.session_state.generated_language = selected_lang
            st.session_state.generated_difficulty = selected_diff

            # Save to Database
            save_chat_session(user_prompt, selected_lang, selected_diff, a1_res, a2_res, a3_res)
            status.update(label="✅ Multi-Agent Pipeline Completed Successfully!", state="complete", expanded=False)

    # ------------------- OUTPUT AREA TABS -------------------
    if st.session_state.code_agent_res and st.session_state.explain_agent_res:
        a1 = st.session_state.prompt_agent_res
        a2 = st.session_state.code_agent_res
        a3 = st.session_state.explain_agent_res
        report_prompt = st.session_state.get('generated_prompt') or user_prompt
        report_lang = st.session_state.get('generated_language') or selected_lang
        report_diff = st.session_state.get('generated_difficulty') or selected_diff
        report_lang_slug = "".join(
            char.lower() if char.isalnum() else "_" for char in report_lang
        ).strip("_") or "solution"
        report_pdf = create_code_report_pdf(
            prompt=report_prompt,
            language=report_lang,
            difficulty=report_diff,
            prompt_analysis=a1,
            code_payload=a2,
            explanation_payload=a3,
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # Agent Classification Banner
        st.markdown(f"""
        <div style="background: rgba(30, 41, 59, 0.6); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 12px 18px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center;">
            <div>
                <span style="color: #94A3B8; font-size: 13px;">Detected Intent:</span> <strong style="color: #60A5FA;">{a1.get('intent', 'Generate Code')}</strong>
                <span style="color: #64748B; margin: 0 8px;">|</span>
                <span style="color: #94A3B8; font-size: 13px;">Topic:</span> <strong style="color: #C084FC;">{a1.get('topic', 'Algorithm')}</strong>
            </div>
            <div>
                <span style="color: #94A3B8; font-size: 13px;">Difficulty:</span> <strong style="color: #FDE68A;">{a1.get('difficulty', 'Medium')}</strong>
            </div>
        </div>
        """, unsafe_allow_html=True)

        tab_code, tab_explain, tab_complexity, tab_dryrun = st.tabs([
            "⚡ Generated Code",
            "💡 Explanation",
            "📊 Complexity",
            "🧪 Dry Run"
        ])

        # TAB 1: GENERATED CODE
        with tab_code:
            st.markdown(f"### Generated `{report_lang}` Solution")
            st.code(a2.get("generated_code", "// Code unavailable"), language=report_lang.lower())

            sample_col1, sample_col2 = st.columns(2)
            with sample_col1:
                st.markdown("**Sample Input:**")
                st.code(a2.get("sample_input", "N/A"), language="text")
            with sample_col2:
                st.markdown("**Sample Output:**")
                st.code(a2.get("sample_output", "N/A"), language="text")

            dl_col, source_col, _ = st.columns([1, 1, 3])
            with dl_col:
                st.download_button(
                    "Download PDF",
                    data=report_pdf,
                    file_name=f"codepilot_{report_lang_slug}_report.pdf",
                    mime="application/pdf",
                    key="dl_pdf_report_btn"
                )
            with source_col:
                st.download_button(
                    "Source Code",
                    data=a2.get("generated_code", ""),
                    file_name=f"solution.{report_lang_slug}",
                    mime="text/plain",
                    key="dl_code_btn"
                )
            st.caption(
                "PDF includes generated code, optimized code, explanation, test cases, edge cases, complexity, and documentation."
            )

        # TAB 2: EXPLANATION
        with tab_explain:
            st.markdown("### 💡 Algorithm Overview")
            st.info(a3.get("algorithm_overview", "Detailed breakdown unavailable."))

            st.markdown("### 📌 Line-by-Line Breakdown")
            lines = a3.get("line_by_line_explanation", [])
            for line_item in lines:
                st.markdown(f"- {line_item}")

            st.markdown("### 💡 Beginner Learning Tips")
            tips = a3.get("beginner_tips", [])
            for tip in tips:
                st.success(tip)

        # TAB 3: COMPLEXITY
        with tab_complexity:
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 14px; color: #94A3B8;">Time Complexity</div>
                    <div style="font-size: 36px; font-weight: 800; color: #60A5FA; margin: 8px 0;">{a2.get('time_complexity', 'O(N)')}</div>
                    <div style="font-size: 13px; color: #CBD5E1;">{a3.get('time_complexity_explanation', '')}</div>
                </div>
                """, unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 14px; color: #94A3B8;">Space Complexity</div>
                    <div style="font-size: 36px; font-weight: 800; color: #C084FC; margin: 8px 0;">{a2.get('space_complexity', 'O(1)')}</div>
                    <div style="font-size: 13px; color: #CBD5E1;">{a3.get('space_complexity_explanation', '')}</div>
                </div>
                """, unsafe_allow_html=True)

        # TAB 4: DRY RUN
        with tab_dryrun:
            st.markdown("### 🧪 Step-by-Step Dry Run Execution Trace")
            steps = a3.get("dry_run_steps", [])
            if steps:
                for step in steps:
                    st.markdown(f"""
                    <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(255,255,255,0.08); border-radius: 10px; padding: 12px 16px; margin-bottom: 8px;">
                        <span style="color: #60A5FA; font-weight: 700;">Step {step.get('step', 1)}:</span> 
                        <span style="color: #F8FAFC; margin-left: 8px;">{step.get('action', '')}</span>
                        <div style="font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #94A3B8; margin-top: 4px;">State: {step.get('state', '')}</div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.caption("No dry run trace generated.")
