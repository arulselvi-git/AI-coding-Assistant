import streamlit as st

def render_footer():
    """Renders modern SaaS footer with brand links and copyright."""
    st.markdown("""
    <div class="footer-container">
        <div class="footer-links">
            <a href="https://github.com" target="_blank" class="footer-link">
                <span>💻 GitHub</span>
            </a>
            <a href="https://linkedin.com" target="_blank" class="footer-link">
                <span>💼 LinkedIn</span>
            </a>
            <a href="mailto:support@codepilot.ai" class="footer-link">
                <span>✉️ Email Us</span>
            </a>
            <a href="#" class="footer-link">
                <span>📜 Terms & Privacy</span>
            </a>
        </div>
        <p style="margin-top: 10px; color: #64748B;">
            © 2026 <strong>CodePilot AI</strong> Inc. All rights reserved. Powered by Advanced Multi-Agent Intelligence.
        </p>
    </div>
    """, unsafe_allow_html=True)
