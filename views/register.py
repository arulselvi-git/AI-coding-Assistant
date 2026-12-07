import re
import streamlit as st
from database import register_user
from components.password_meter import render_password_meter, get_password_strength

def render_register_page():
    """Renders Page 3 - Register with password meter and profile preferences."""

    spacer_left, reg_col, spacer_right = st.columns([1, 3, 1])

    with reg_col:
        st.markdown("""
        <div class="glass-card-static" style="margin-top: 10px; text-align: center; border: 1px solid rgba(37, 99, 235, 0.3);">
            <div style="font-size: 36px; margin-bottom: 8px;">🚀</div>
            <h2 style="font-size: 26px; font-weight: 800; color: #FFFFFF; margin-bottom: 6px;">
                Create Your <span class="gradient-text">CodePilot AI Account</span>
            </h2>
            <p style="font-size: 14px; color: #94A3B8; margin-bottom: 20px;">
                Get instant access to AI code generation, bug fixing, code conversion, and static review agents.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        with st.form("register_form"):
            c1, c2 = st.columns(2)
            with c1:
                full_name = st.text_input("Full Name", placeholder="Alex Mercer", key="reg_name")
            with c2:
                username = st.text_input("Username", placeholder="alex_dev", key="reg_username")

            email = st.text_input("Work Email", placeholder="alex@company.com", key="reg_email")

            pc1, pc2 = st.columns(2)
            with pc1:
                password = st.text_input("Password", type="password", placeholder="••••••••••••", key="reg_pwd")
            with pc2:
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="••••••••••••", key="reg_confirm_pwd")

            # Password Strength Meter Component
            if password:
                render_password_meter(password)

            st.markdown("<hr style='border: none; height: 1px; background: rgba(255,255,255,0.08); margin: 16px 0;'/>", unsafe_allow_html=True)

            # Profile Preferences
            pref_col1, pref_col2 = st.columns(2)
            with pref_col1:
                fav_lang = st.selectbox(
                    "Primary Programming Language",
                    ["Python", "JavaScript", "TypeScript", "Java", "C++", "C", "Go", "SQL"],
                    key="reg_fav_lang"
                )
            with pref_col2:
                experience = st.selectbox(
                    "Programming Experience Level",
                    ["Beginner (0-2 yrs)", "Intermediate (2-5 yrs)", "Senior (5+ yrs)", "Tech Lead / Architect"],
                    key="reg_experience"
                )

            st.markdown("<br>", unsafe_allow_html=True)
            accept_terms = st.checkbox("I accept the CodePilot AI Terms of Service and Privacy Policy", key="reg_terms")

            st.markdown("<br>", unsafe_allow_html=True)
            submit_reg = st.form_submit_button("✨ Create CodePilot Account")

            if submit_reg:
                # Validations
                if not full_name or not username or not email or not password:
                    st.error("⚠️ Please fill in all required fields.")
                elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                    st.error("⚠️ Please enter a valid email address.")
                elif password != confirm_password:
                    st.error("❌ Passwords do not match. Please try again.")
                elif len(password) < 6:
                    st.error("⚠️ Password must be at least 6 characters long.")
                elif not accept_terms:
                    st.warning("⚠️ You must accept the Terms of Service to create an account.")
                else:
                    success, msg = register_user(
                        full_name.strip(),
                        username.strip(),
                        email.strip(),
                        password.strip(),
                        fav_lang,
                        experience
                    )
                    if success:
                        st.success("🎉 Account created successfully! Please log in to continue.")
                        st.session_state.page = "login"
                        st.toast("Registration successful!", icon="✅")
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align: center; font-size: 14px; color: #94A3B8;">
            Already have an account?
        </div>
        """, unsafe_allow_html=True)

        if st.button("🔐 Sign In Here", key="reg_to_login_btn"):
            st.session_state.page = "login"
            st.rerun()
