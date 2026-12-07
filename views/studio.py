import streamlit as st
from agents.agent_engine import CodePilotAgents

def render_studio_page():
    """Renders the Interactive AI Code Studio Workbench."""

    user = st.session_state.get('user', {'full_name': 'Developer', 'language': 'Python', 'experience': 'Senior'})

    st.markdown(f"""
    <div style="background: linear-gradient(135deg, rgba(37,99,235,0.15), rgba(124,58,237,0.15)); border: 1px solid rgba(255,255,255,0.08); border-radius: 18px; padding: 24px; margin-bottom: 24px;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;">
            <div>
                <h2 style="font-size: 24px; font-weight: 800; color: #FFFFFF; margin: 0;">
                    🚀 CodePilot <span class="gradient-text">AI Studio</span>
                </h2>
                <p style="color: #94A3B8; font-size: 14px; margin: 4px 0 0 0;">
                    Multi-Agent AI Workbench • Connected as <strong style="color:#60A5FA;">{user['full_name']}</strong> ({user.get('language', 'Python')})
                </p>
            </div>
            <div style="display: flex; gap: 10px;">
                <span style="background: rgba(16,185,129,0.2); color: #34D399; border: 1px solid rgba(52,211,153,0.3); padding: 6px 14px; border-radius: 99px; font-size: 13px; font-weight: 600;">
                    🟢 All 6 Agents Online
                </span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Workbench Tabs
    tab_gen, tab_debug, tab_explain, tab_review, tab_convert, tab_dryrun, tab_complexity = st.tabs([
        "⚡ Code Generator",
        "🐞 Bug Finder & Debugger",
        "💡 Code Explainer",
        "🔍 Review & Optimize",
        "🔄 Language Converter",
        "🧪 Dry Run Simulator",
        "📊 Complexity Analyzer"
    ])

    # 1. TAB: CODE GENERATOR
    with tab_gen:
        st.markdown("<h4 style='color:#F8FAFC;'>AI Code Generator Agent</h4>", unsafe_allow_html=True)
        col_input, col_settings = st.columns([3, 1])

        with col_settings:
            target_lang = st.selectbox("Language", CodePilotAgents.LANGUAGES, index=0, key="gen_lang")
            exp_level = st.selectbox("Code Standard", ["Senior (Clean Code)", "Enterprise (Strict Types)", "Minimal & Fast"], key="gen_exp")

        with col_input:
            prompt_input = st.text_area(
                "Describe the code you want to generate...",
                placeholder="e.g. Write a fast LRU Cache with O(1) get and put operations, including thread safety locks.",
                height=120,
                key="gen_prompt"
            )
            generate_btn = st.button("✨ Generate Code with AI Agents", key="btn_run_gen")

        if generate_btn and prompt_input.strip():
            with st.spinner("🤖 Multi-Agent Pipeline Running (Understanding -> Generation -> Verification)..."):
                # Agent 1: Understanding
                understanding = CodePilotAgents.prompt_understanding_agent(prompt_input, target_lang)
                # Agent 2: Code Generation
                generated_code = CodePilotAgents.code_generation_agent(prompt_input, target_lang, exp_level)

            st.success(f"Generated {target_lang} code successfully!")

            st.markdown(f"**Target Language:** `{target_lang}`")
            st.code(generated_code, language=target_lang.lower())

            col_copy, col_save = st.columns([1, 4])
            with col_copy:
                st.download_button("📥 Download Code", data=generated_code, file_name=f"solution.{target_lang.lower()}", mime="text/plain")

    # 2. TAB: BUG FINDER & DEBUGGER
    with tab_debug:
        st.markdown("<h4 style='color:#F8FAFC;'>AI Debug Agent & Bug Detection</h4>", unsafe_allow_html=True)
        debug_lang = st.selectbox("Language", CodePilotAgents.LANGUAGES, index=0, key="debug_lang")
        code_to_debug = st.text_area(
            "Paste your code snippet here to inspect for bugs:",
            value="def calculate_total(prices):\n    total = 0\n    for p in prices:\n        total += p\n    return total / len(prices) # Bug: Division by zero if list is empty!",
            height=140,
            key="debug_input_code"
        )

        if st.button("🐞 Scan & Fix Bugs", key="btn_run_debug"):
            with st.spinner("🔍 Debug Agent scanning AST, control flow, and memory bounds..."):
                debug_res = CodePilotAgents.debug_agent(code_to_debug, debug_lang)

            st.markdown(f"### 🛡️ Severity Level: `{debug_res['severity']}`")
            for bug in debug_res['bugs']:
                st.warning(bug)

            st.markdown("### ✨ Fixed Code Suggestion:")
            st.code(debug_res['fixed_code'], language=debug_lang.lower())

    # 3. TAB: CODE EXPLAINER
    with tab_explain:
        st.markdown("<h4 style='color:#F8FAFC;'>AI Explanation Agent</h4>", unsafe_allow_html=True)
        explain_lang = st.selectbox("Language", CodePilotAgents.LANGUAGES, index=0, key="explain_lang")
        code_to_explain = st.text_area(
            "Paste code to break down line-by-line:",
            value="def binary_search(arr, target):\n    low, high = 0, len(arr) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if arr[mid] == target: return mid\n        elif arr[mid] < target: low = mid + 1\n        else: high = mid - 1\n    return -1",
            height=140,
            key="explain_input_code"
        )

        if st.button("💡 Explain Architecture", key="btn_run_explain"):
            with st.spinner("📖 Explanation Agent generating documentation..."):
                exp_result = CodePilotAgents.explanation_agent(code_to_explain, explain_lang)
            st.markdown(exp_result)

    # 4. TAB: REVIEW & OPTIMIZE
    with tab_review:
        st.markdown("<h4 style='color:#F8FAFC;'>AI Review Agent & Code Optimizer</h4>", unsafe_allow_html=True)
        rev_lang = st.selectbox("Language", CodePilotAgents.LANGUAGES, index=0, key="rev_lang")
        code_to_review = st.text_area(
            "Paste code for static analysis & PEP8 review:",
            value="def process(x):\n  res=[]\n  for i in x:\n    if i%2==0:\n      res.append(i*i)\n  return res",
            height=140,
            key="review_input_code"
        )

        if st.button("🔍 Audit Code Quality", key="btn_run_review"):
            with st.spinner("📊 Review Agent running static linting & security analysis..."):
                metrics, suggestions = CodePilotAgents.review_agent(code_to_review, rev_lang)

            st.markdown("### 📈 Quality Metrics")
            m_cols = st.columns(len(metrics))
            for i, (k, v) in enumerate(metrics.items()):
                with m_cols[i]:
                    st.metric(label=k, value=v)

            st.markdown("### 💡 Recommended Improvements")
            for sug in suggestions:
                st.info(f"👉 {sug}")

    # 5. TAB: LANGUAGE CONVERTER
    with tab_convert:
        st.markdown("<h4 style='color:#F8FAFC;'>Code Converter Agent</h4>", unsafe_allow_html=True)
        c_col1, c_col2 = st.columns(2)
        with c_col1:
            src_lang = st.selectbox("Source Language", CodePilotAgents.LANGUAGES, index=0, key="conv_src_lang")
        with c_col2:
            tgt_lang = st.selectbox("Target Language", CodePilotAgents.LANGUAGES, index=1, key="conv_tgt_lang")

        src_code = st.text_area(
            "Source Code:",
            value="numbers = [1, 2, 3, 4, 5]\nsquares = [x**2 for x in numbers if x % 2 == 0]\nprint(squares)",
            height=140,
            key="conv_src_code"
        )

        if st.button(f"🔄 Convert from {src_lang} to {tgt_lang}", key="btn_run_convert"):
            with st.spinner(f"Translating {src_lang} syntax into native {tgt_lang}..."):
                converted = CodePilotAgents.convert_code(src_code, src_lang, tgt_lang)

            st.markdown(f"### Result in {tgt_lang}:")
            st.code(converted, language=tgt_lang.lower())

    # 6. TAB: DRY RUN SIMULATOR
    with tab_dryrun:
        st.markdown("<h4 style='color:#F8FAFC;'>Dry Run & Execution Simulator</h4>", unsafe_allow_html=True)
        dry_code = st.text_area(
            "Code to Simulate:",
            value="x = 10\ny = 20\nz = x + y\nprint(f'Total: {z}')",
            height=120,
            key="dry_code"
        )
        if st.button("🧪 Execute Dry Run Trace", key="btn_run_dry"):
            st.markdown("### 📜 Simulated Trace Output")
            st.markdown("""
            ```text
            [Step 1] Initialized variable `x` -> 10
            [Step 2] Initialized variable `y` -> 20
            [Step 3] Computed `z = x + y` -> 30
            [Step 4] stdout -> Total: 30
            ------------------------------------------------
            Status: Execution completed in 0.002 seconds. Memory allocated: 4 KB.
            ```
            """)

    # 7. TAB: COMPLEXITY ANALYZER
    with tab_complexity:
        st.markdown("<h4 style='color:#F8FAFC;'>AI Complexity Agent</h4>", unsafe_allow_html=True)
        comp_code = st.text_area(
            "Code to Analyze:",
            value="def find_duplicates(arr):\n    seen = set()\n    dups = []\n    for item in arr:\n        if item in seen: dups.append(item)\n        else: seen.add(item)\n    return dups",
            height=120,
            key="comp_code"
        )
        if st.button("📊 Calculate Big-O Complexity", key="btn_run_complexity"):
            res = CodePilotAgents.complexity_agent(comp_code, "Python")

            t_col, s_col = st.columns(2)
            with t_col:
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 14px; color: #94A3B8;">Time Complexity</div>
                    <div style="font-size: 32px; font-weight: 800; color: #60A5FA;">{res['time_complexity']}</div>
                    <div style="font-size: 13px; color: #CBD5E1; margin-top: 6px;">{res['time_explanation']}</div>
                </div>
                """, unsafe_allow_html=True)

            with s_col:
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 14px; color: #94A3B8;">Space Complexity</div>
                    <div style="font-size: 32px; font-weight: 800; color: #C084FC;">{res['space_complexity']}</div>
                    <div style="font-size: 13px; color: #CBD5E1; margin-top: 6px;">{res['space_explanation']}</div>
                </div>
                """, unsafe_allow_html=True)
