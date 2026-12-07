import re
import streamlit as st

def get_password_strength(password: str):
    """Calculates password score (0-100) and strength level description."""
    if not password:
        return 0, "Empty", "#64748B"

    score = 0
    if len(password) >= 6:
        score += 25
    if len(password) >= 10:
        score += 15
    if re.search(r'[A-Z]', password):
        score += 20
    if re.search(r'[a-z]', password):
        score += 15
    if re.search(r'[0-9]', password):
        score += 15
    if re.search(r'[^A-Za-z0-9]', password):
        score += 10

    if score < 40:
        return score, "Weak", "#EF4444"
    elif score < 70:
        return score, "Moderate", "#F59E0B"
    elif score < 90:
        return score, "Strong", "#10B981"
    else:
        return score, "Enterprise Grade", "#3B82F6"

def render_password_meter(password: str):
    """Renders visual password strength meter."""
    score, label, color = get_password_strength(password)
    
    st.markdown(f"""
    <div style="margin-top: 6px; margin-bottom: 12px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="font-size: 12px; color: #94A3B8; font-weight: 500;">Password Strength</span>
            <span style="font-size: 12px; color: {color}; font-weight: 700;">{label}</span>
        </div>
        <div style="width: 100%; height: 6px; background: rgba(255,255,255,0.1); border-radius: 999px; overflow: hidden;">
            <div style="width: {score}%; height: 100%; background: {color}; transition: width 0.3s ease;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
