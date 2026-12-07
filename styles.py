import streamlit as st

def inject_custom_css():
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

    /* Global Application Reset & Theme */
    html, body, [class*="st-"], .stApp {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        background-color: #0F172A !important;
        color: #F8FAFC !important;
    }

    /* Main Container Padding */
    .stApp > header {
        background: transparent !important;
    }
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 4rem !important;
        max-width: 1240px !important;
    }

    /* Animated Background for Hero */
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    @keyframes pulseGlow {
        0%, 100% { opacity: 0.4; transform: scale(1); }
        50% { opacity: 0.8; transform: scale(1.05); }
    }

    @keyframes floatCard {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-8px); }
    }

    /* Glassmorphism Card System */
    .glass-card {
        background: rgba(30, 41, 59, 0.65) !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 16px !important;
        padding: 24px !important;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }

    .glass-card:hover {
        border-color: rgba(124, 58, 237, 0.5) !important;
        box-shadow: 0 12px 40px 0 rgba(37, 99, 235, 0.25), 0 0 20px rgba(124, 58, 237, 0.2) !important;
        transform: translateY(-4px) !important;
    }

    .glass-card-static {
        background: rgba(30, 41, 59, 0.6) !important;
        backdrop-filter: blur(16px) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 16px !important;
        padding: 24px !important;
    }

    /* Gradient Typography */
    .gradient-text {
        background: linear-gradient(135deg, #60A5FA 0%, #3B82F6 30%, #A855F7 70%, #EC4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        letter-spacing: -0.02em;
    }

    .sub-gradient-text {
        background: linear-gradient(135deg, #93C5FD 0%, #C084FC 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    /* Custom Gradient Buttons */
    .gradient-btn {
        background: linear-gradient(135deg, #2563EB 0%, #7C3AED 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 28px !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        letter-spacing: 0.3px !important;
        box-shadow: 0 4px 20px rgba(37, 99, 235, 0.35) !important;
        transition: all 0.25s ease !important;
        cursor: pointer !important;
        text-align: center;
        text-decoration: none;
        display: inline-block;
    }

    .gradient-btn:hover {
        box-shadow: 0 6px 28px rgba(124, 58, 237, 0.5) !important;
        transform: translateY(-2px) !important;
        filter: brightness(1.1) !important;
    }

    /* Streamlit Primary Button Overrides */
    div.stButton > button {
        background: linear-gradient(135deg, #2563EB 0%, #7C3AED 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        padding: 0.6rem 1.4rem !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        transition: all 0.25s ease !important;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3) !important;
        width: 100%;
    }

    div.stButton > button:hover {
        border-color: #A855F7 !important;
        box-shadow: 0 6px 25px rgba(124, 58, 237, 0.5) !important;
        transform: translateY(-2px) !important;
        color: #FFFFFF !important;
    }

    /* Form Text & Password Inputs */
    div.stTextInput > div > div > input, 
    div.stSelectbox > div > div > div,
    div.stTextArea > div > div > textarea {
        background-color: rgba(15, 23, 42, 0.8) !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-radius: 10px !important;
        padding: 10px 14px !important;
        font-size: 14px !important;
    }

    div.stTextInput > div > div > input:focus, 
    div.stSelectbox > div > div > div:focus,
    div.stTextArea > div > div > textarea:focus {
        border-color: #3B82F6 !important;
        box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.25) !important;
    }

    /* Language Badges */
    .lang-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(30, 41, 59, 0.8);
        border: 1px solid rgba(255, 255, 255, 0.12);
        padding: 8px 16px;
        border-radius: 9999px;
        font-size: 14px;
        font-weight: 600;
        color: #E2E8F0;
        margin: 6px;
        transition: all 0.2s ease;
    }

    .lang-badge:hover {
        background: rgba(59, 130, 246, 0.2);
        border-color: #60A5FA;
        transform: translateY(-2px);
        color: #FFFFFF;
    }

    /* Custom Header / Navigation Bar */
    .navbar-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 28px;
        background: rgba(15, 23, 42, 0.75);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        margin-bottom: 24px;
    }

    .logo-container {
        display: flex;
        align-items: center;
        gap: 12px;
        font-weight: 800;
        font-size: 22px;
        color: #FFFFFF;
        text-decoration: none;
    }

    .logo-icon {
        width: 38px;
        height: 38px;
        background: linear-gradient(135deg, #2563EB, #7C3AED);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 900;
        font-size: 20px;
        color: white;
        box-shadow: 0 0 15px rgba(124, 58, 237, 0.5);
    }

    /* Hero Banner Styling */
    .hero-banner {
        background: linear-gradient(-45deg, #0F172A, #1E1B4B, #0F172A, #1E293B);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
        border-radius: 24px;
        padding: 60px 32px;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.08);
        position: relative;
        overflow: hidden;
        margin-bottom: 40px;
    }

    .hero-glow {
        position: absolute;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(124, 58, 237, 0.35) 0%, rgba(37, 99, 235, 0) 70%);
        top: -100px;
        left: 50%;
        transform: translateX(-50%);
        pointer-events: none;
        animation: pulseGlow 6s infinite ease-in-out;
    }

    /* Feature & Agent Cards Grid */
    .card-title {
        font-size: 18px;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .card-desc {
        font-size: 14px;
        color: #94A3B8;
        line-height: 1.6;
    }

    /* Icon Box */
    .icon-box {
        width: 42px;
        height: 42px;
        border-radius: 10px;
        background: rgba(37, 99, 235, 0.15);
        border: 1px solid rgba(59, 130, 246, 0.3);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
    }

    /* Footer styling */
    .footer-container {
        border-top: 1px solid rgba(255, 255, 255, 0.08);
        padding-top: 32px;
        margin-top: 60px;
        text-align: center;
        color: #64748B;
        font-size: 14px;
    }

    .footer-links {
        display: flex;
        justify-content: center;
        gap: 24px;
        margin-bottom: 16px;
    }

    .footer-link {
        color: #94A3B8;
        text-decoration: none;
        transition: color 0.2s ease;
        font-weight: 500;
    }

    .footer-link:hover {
        color: #3B82F6;
    }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(15, 23, 42, 0.6);
        padding: 6px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }

    .stTabs [data-baseweb="tab"] {
        height: 44px;
        white-space: pre;
        border-radius: 8px;
        color: #94A3B8;
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #2563EB, #7C3AED) !important;
        color: #FFFFFF !important;
    }

    /* Code Editor Styling */
    pre, code {
        font-family: 'JetBrains Mono', monospace !important;
        border-radius: 10px !important;
    }

    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
