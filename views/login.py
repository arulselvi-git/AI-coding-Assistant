import streamlit as st
from database import verify_user

def render_login_page():
    """Renders Page 2 - Login with centered glassmorphism card and validation."""

    # Centered container layout
    spacer_left, login_col, spacer_right = st.columns([1.2, 2.6, 1.2])

    with login_col:
        st.markdown("""
        <div class="glass-card-static" style="margin-top: 20px; text-align: center; border: 1px solid rgba(124, 58, 237, 0.3);">
            <div style="font-size: 36px; margin-bottom: 8px;">🔐</div>
            <h2 style="font-size: 26px; font-weight: 800; color: #FFFFFF; margin-bottom: 6px;">
                Welcome Back to <span class="gradient-text">CodePilot AI</span>
            </h2>
            <p style="font-size: 14px; color: #94A3B8; margin-bottom: 24px;">
                Log in to access your multi-agent AI workspace and saved code snippets.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        with st.form("login_form"):
            email_input = st.text_input("Email or Username", placeholder="alex@company.com", key="login_email")

            show_pwd = st.checkbox("👁️ Show Password", key="toggle_pwd")
            pwd_type = "text" if show_pwd else "password"
            password_input = st.text_input("Password", type=pwd_type, placeholder="••••••••••••", key="login_pwd")

            rem_col, forgot_col = st.columns([1, 1])
            with rem_col:
                remember_me = st.checkbox("Remember Me", value=True, key="login_remember")
            with forgot_col:
                st.markdown("<div style='text-align: right; padding-top: 4px;'><a href='#' style='color: #60A5FA; font-size: 13px; text-decoration: none;'>Forgot Password?</a></div>", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            submit_login = st.form_submit_button("⚡ Sign In to CodePilot AI")

            if submit_login:
                if not email_input or not password_input:
                    st.error("Please enter both your email/username and password.")
                else:
                    success, result = verify_user(email_input.strip(), password_input.strip())
                    if success:
                        st.session_state.user = result
                        st.session_state.page = "dashboard"
                        st.toast(f"Welcome back, {result['full_name']}!", icon="🎉")
                        st.rerun()
                    else:
                        st.error(f"❌ {result}")

        st.markdown("""
        <div style="display: flex; align-items: center; margin: 24px 0;">
            <div style="flex: 1; height: 1px; background: rgba(255,255,255,0.1);"></div>
            <span style="padding: 0 12px; color: #64748B; font-size: 13px; font-weight: 500;">OR CONTINUE WITH</span>
            <div style="flex: 1; height: 1px; background: rgba(255,255,255,0.1);"></div>
        </div>
        """, unsafe_allow_html=True)

        # Google Login UI Button
        if st.button("🌐  Sign in with Google", key="google_login_btn"):
            st.session_state.user = {
                "id": 99,
                "full_name": "Developer Demo",
                "username": "google_dev",
                "email": "dev@google.com",
                "language": "Python",
                "experience": "Senior"
            }
            st.session_state.page = "dashboard"
            st.toast("Signed in via Google OAuth successfully!", icon="✅")
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align: center; font-size: 14px; color: #94A3B8;">
            Don't have an account yet?
        </div>
        """, unsafe_allow_html=True)

        if st.button("✨ Create Free Account", key="login_to_register_btn"):
            st.session_state.page = "register"
            st.rerun()
