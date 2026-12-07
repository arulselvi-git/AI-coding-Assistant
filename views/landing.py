import streamlit as st

def render_landing_page():
    """Renders Page 1 Landing Page for CodePilot AI."""

    # ------------------- HERO SECTION -------------------
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-glow"></div>
        <div style="font-size: 14px; font-weight: 700; color: #60A5FA; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 12px;">
            ✨ Next-Generation Multi-Agent AI Coding Platform
        </div>
        <h1 style="font-size: 48px; font-weight: 800; color: #FFFFFF; line-height: 1.2; margin-bottom: 16px;">
            Your Personal <span class="gradient-text">AI Coding Assistant</span>
        </h1>
        <p style="font-size: 18px; color: #94A3B8; max-width: 680px; margin: 0 auto 32px auto; line-height: 1.6;">
            Generate, Explain, Debug, Optimize and Review Code using specialized AI Agents. Boost your developer productivity 10x.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Hero CTA Buttons
    cta_col1, cta_col2, cta_col3, cta_col4 = st.columns([2, 3, 3, 2])
    with cta_col2:
        if st.button("🚀 Login to Start Coding", key="hero_start_coding"):
            if st.session_state.get('user'):
                st.session_state.page = "dashboard"
            else:
                st.session_state.page = "login"
            st.rerun()

    with cta_col3:
        if st.button("⚡ Instant Demo Access", key="hero_try_demo"):
            # Set demo user session
            st.session_state.user = {
                "id": 1,
                "full_name": "Demo Developer",
                "username": "demo_user",
                "email": "demo@codepilot.ai",
                "language": "Python",
                "experience": "Senior"
            }
            st.session_state.page = "dashboard"
            st.toast("Welcome to CodePilot AI Demo Workbench!", icon="🚀")
            st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Floating Glass Cards Showcase (Demo Preview in Hero)
    hero_card1, hero_card2 = st.columns(2)
    with hero_card1:
        st.markdown("""
        <div class="glass-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <span style="font-weight:700; color:#60A5FA;">🤖 Prompt Understanding Agent</span>
                <span style="background:rgba(37,99,235,0.2); color:#93C5FD; padding:4px 10px; border-radius:12px; font-size:12px;">Active</span>
            </div>
            <code style="color:#A7F3D0; font-size:13px;">> Analyzing prompt: "Write a high-performance Fibonacci function in Python"</code>
            <p style="color:#94A3B8; font-size:13px; margin-top:8px;">Deconstructs requirements, selects algorithm, and prepares AST verification payload.</p>
        </div>
        """, unsafe_allow_html=True)

    with hero_card2:
        st.markdown("""
        <div class="glass-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <span style="font-weight:700; color:#C084FC;">⚡ Code Generation & Explanation Agents</span>
                <span style="background:rgba(124,58,237,0.2); color:#C084FC; padding:4px 10px; border-radius:12px; font-size:12px;">Verified</span>
            </div>
            <code style="color:#FDE68A; font-size:13px;">Time: O(N) | Space: O(1) | Dry Run Execution Trace Ready</code>
            <p style="color:#94A3B8; font-size:13px; margin-top:8px;">Generates clean code, line-by-line explanations, and step-by-step dry run tables.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    # ------------------- FEATURES SECTION -------------------
    st.markdown("""
    <div style="text-align: center; margin-bottom: 36px;" id="features">
        <h2 style="font-size: 32px; font-weight: 800; color: #FFFFFF;">
            Powerful <span class="gradient-text">Features</span> for Developers
        </h2>
        <p style="color: #94A3B8; font-size: 16px;">Everything you need to write, debug, and ship production-grade code faster.</p>
    </div>
    """, unsafe_allow_html=True)

    features = [
        {"icon": "⚡", "title": "AI Code Generator", "desc": "Transform natural language prompts into clean, tested production code across 10 languages."},
        {"icon": "🐞", "title": "Bug Detection", "desc": "Instantly pinpoint runtime exceptions, memory leaks, logic bugs, and null pointer risks."},
        {"icon": "💡", "title": "Code Explanation", "desc": "Get line-by-line architectural breakdowns and plain-English explanations of complex algorithms."},
        {"icon": "🔍", "title": "Code Review", "desc": "Comprehensive static analysis, style compliance (PEP8/Lint), and security audit reports."},
        {"icon": "🚀", "title": "Code Optimization", "desc": "Refactor inefficient loops, reduce complexity, and boost execution speed."},
        {"icon": "🔄", "title": "Code Converter", "desc": "Seamlessly translate code snippets between Python, JS, TypeScript, Java, C++, Go, Rust, PHP, and SQL."},
        {"icon": "🧪", "title": "Dry Run Simulator", "desc": "Simulate step-by-step code execution flow and inspect variable states safely."},
        {"icon": "📊", "title": "Complexity Analysis", "desc": "Automatic Big-O time ($\mathcal{O}(N)$) and space ($\mathcal{O}(1)$) complexity calculations."}
    ]

    f_cols1 = st.columns(4)
    for i in range(4):
        with f_cols1[i]:
            f = features[i]
            st.markdown(f"""
            <div class="glass-card" style="height: 100%;">
                <div class="icon-box" style="margin-bottom: 14px;">{f['icon']}</div>
                <div class="card-title">{f['title']}</div>
                <div class="card-desc">{f['desc']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    f_cols2 = st.columns(4)
    for i in range(4):
        with f_cols2[i]:
            f = features[i+4]
            st.markdown(f"""
            <div class="glass-card" style="height: 100%;">
                <div class="icon-box" style="margin-bottom: 14px;">{f['icon']}</div>
                <div class="card-title">{f['title']}</div>
                <div class="card-desc">{f['desc']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    # ------------------- SUPPORTED LANGUAGES -------------------
    st.markdown("""
    <div style="text-align: center; margin-bottom: 28px;" id="languages">
        <h2 style="font-size: 32px; font-weight: 800; color: #FFFFFF;">
            Supported <span class="gradient-text">Languages</span>
        </h2>
        <p style="color: #94A3B8; font-size: 16px;">First-class intelligence and syntax support for major tech stacks.</p>
    </div>
    """, unsafe_allow_html=True)

    langs = [
        {"name": "Python", "icon": "🐍", "desc": "Data Science & Backend"},
        {"name": "Java", "icon": "☕", "desc": "Enterprise Systems"},
        {"name": "C", "icon": "🔧", "desc": "Systems Programming"},
        {"name": "C++", "icon": "⚡", "desc": "High Performance"},
        {"name": "JavaScript", "icon": "🟨", "desc": "Web & Node.js"},
        {"name": "TypeScript", "icon": "🟦", "desc": "Type-Safe Frontend"},
        {"name": "Go", "icon": "🐹", "desc": "Cloud Native microservices"},
        {"name": "Rust", "icon": "🦀", "desc": "Memory-Safe Systems"},
        {"name": "PHP", "icon": "🐘", "desc": "Web Applications"},
        {"name": "SQL", "icon": "🗄️", "desc": "Databases & Analytics"}
    ]

    l_cols = st.columns(5)
    for idx, lang in enumerate(langs):
        with l_cols[idx % 5]:
            st.markdown(f"""
            <div class="glass-card" style="text-align: center; padding: 20px !important; margin-bottom: 16px;">
                <div style="font-size: 32px; margin-bottom: 8px;">{lang['icon']}</div>
                <div style="font-weight: 700; font-size: 16px; color: #FFFFFF;">{lang['name']}</div>
                <div style="font-size: 12px; color: #94A3B8; margin-top: 4px;">{lang['desc']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    # ------------------- AI AGENTS SECTION -------------------
    st.markdown("""
    <div style="text-align: center; margin-bottom: 36px;" id="agents">
        <h2 style="font-size: 32px; font-weight: 800; color: #FFFFFF;">
            Multi-Agent <span class="gradient-text">AI Architecture</span>
        </h2>
        <p style="color: #94A3B8; font-size: 16px;">3 specialized AI agents working together in structured JSON pipeline.</p>
    </div>
    """, unsafe_allow_html=True)

    agents = [
        {"name": "Prompt Understanding Agent", "role": "Parses intent, target language specs, topics, and structural constraints into JSON.", "badge": "Agent 1"},
        {"name": "Code Generation Agent", "role": "Generates production code with edge cases, sample input/output, and Big-O metadata.", "badge": "Agent 2"},
        {"name": "Code Explanation Agent", "role": "Produces line-by-line algorithm breakdowns, dry run trace execution, and beginner tips.", "badge": "Agent 3"}
    ]

    a_cols = st.columns(3)
    for i in range(3):
        with a_cols[i]:
            ag = agents[i]
            st.markdown(f"""
            <div class="glass-card" style="height: 100%;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                    <span style="font-weight: 800; font-size: 16px; color: #F8FAFC;">{ag['name']}</span>
                    <span style="background: rgba(124, 58, 237, 0.25); color: #C084FC; font-size: 11px; padding: 3px 8px; border-radius: 99px; font-weight: 600;">{ag['badge']}</span>
                </div>
                <div style="font-size: 14px; color: #94A3B8; line-height: 1.5;">{ag['role']}</div>
            </div>
            """, unsafe_allow_html=True)

    # ------------------- CALL TO ACTION BANNER -------------------
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(37,99,235,0.2), rgba(124,58,237,0.2)); border: 1px solid rgba(124,58,237,0.4); border-radius: 20px; padding: 40px; text-align: center;">
        <h2 style="font-size: 28px; font-weight: 800; color: #FFFFFF; margin-bottom: 12px;">
            Ready to Experience Multi-Agent AI Coding?
        </h2>
        <p style="color: #CBD5E1; font-size: 16px; max-width: 600px; margin: 0 auto 24px auto;">
            Log in to your account or try the instant interactive AI dashboard.
        </p>
    </div>
    """, unsafe_allow_html=True)

    cta_btn_col1, cta_btn_col2, cta_btn_col3 = st.columns([3, 2, 3])
    with cta_btn_col2:
        if st.button("🔐 Login to Access Dashboard", key="landing_final_cta"):
            if st.session_state.get('user'):
                st.session_state.page = "dashboard"
            else:
                st.session_state.page = "login"
            st.rerun()
