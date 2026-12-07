import streamlit as st

def render_navbar():
    """Renders top navigation bar with brand logo, page navigation, and authentication state."""
    current_page = st.session_state.get('page', 'landing')
    user = st.session_state.get('user', None)

    col_logo, col_nav, col_auth = st.columns([2, 5.5, 2.5])

    with col_logo:
        st.markdown("""
        <div class="logo-container">
            <div class="logo-icon">⚡</div>
            <span>CodePilot <span class="gradient-text">AI</span></span>
        </div>
        """, unsafe_allow_html=True)

    with col_nav:
        nav_cols = st.columns(5)
        with nav_cols[0]:
            if st.button("Home", key="nav_home"):
                st.session_state.page = "landing"
                st.rerun()
        with nav_cols[1]:
            if st.button("Features", key="nav_features"):
                st.session_state.page = "landing"
                st.session_state.scroll_target = "features"
                st.rerun()
        with nav_cols[2]:
            if st.button("Languages", key="nav_languages"):
                st.session_state.page = "landing"
                st.session_state.scroll_target = "languages"
                st.rerun()
        with nav_cols[3]:
            if st.button("Agents", key="nav_agents"):
                st.session_state.page = "landing"
                st.session_state.scroll_target = "agents"
                st.rerun()
        with nav_cols[4]:
            if st.button("Dashboard", key="nav_dashboard_link"):
                if st.session_state.get('user'):
                    st.session_state.page = "dashboard"
                else:
                    st.session_state.page = "login"
                st.rerun()

    with col_auth:
        auth_cols = st.columns([1.5, 1])
        if user:
            with auth_cols[0]:
                st.markdown(f"<div style='text-align: right; font-weight: 600; padding-top: 8px; color: #93C5FD;'>👤 {user['full_name'].split()[0]}</div>", unsafe_allow_html=True)
            with auth_cols[1]:
                if st.button("Logout", key="btn_logout"):
                    st.session_state.user = None
                    st.session_state.page = "landing"
                    st.toast("Logged out successfully", icon="👋")
                    st.rerun()
        else:
            with auth_cols[0]:
                if st.button("Login", key="btn_nav_login"):
                    st.session_state.page = "login"
                    st.rerun()
            with auth_cols[1]:
                if st.button("Register", key="btn_nav_register"):
                    st.session_state.page = "register"
                    st.rerun()

    st.markdown("<hr style='border: none; height: 1px; background: rgba(255,255,255,0.08); margin: 12px 0 24px 0;'/>", unsafe_allow_html=True)
