import streamlit as st

# 1. Page Configuration (Must be first Streamlit command)
st.set_page_config(
    page_title="CodePilot AI - Multi-Agent AI Coding Assistant",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Imports after page configuration
from utils.helper import inject_styles
from components.navbar import render_navbar
from components.footer import render_footer
from views.landing import render_landing_page
from views.login import render_login_page
from views.register import render_register_page
from pages.dashboard import render_dashboard

def main():
    """Main application launcher managing landing, login, register, and dashboard routing."""
    inject_styles("styles/style.css")

    # Session State Initialization
    if 'page' not in st.session_state:
        st.session_state.page = 'landing'
    if 'user' not in st.session_state:
        st.session_state.user = None

    # Render Top Navigation Bar
    render_navbar()

    # Route according to current page state
    current_page = st.session_state.get('page', 'landing')

    if current_page == 'landing':
        render_landing_page()
    elif current_page == 'login':
        render_login_page()
    elif current_page == 'register':
        render_register_page()
    elif current_page == 'dashboard':
        # If user attempts to enter dashboard without logging in, redirect to login
        if not st.session_state.get('user'):
            st.session_state.page = 'login'
            st.rerun()
        else:
            render_dashboard()
    else:
        render_landing_page()

    # Render Footer
    render_footer()

if __name__ == "__main__":
    main()
