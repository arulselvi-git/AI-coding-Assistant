import json
import re
import streamlit as st
import config

try:
    import google.generativeai as genai
    GEMINI_SDK_AVAILABLE = True
except ImportError:
    GEMINI_SDK_AVAILABLE = False

def inject_styles(css_path="styles/style.css"):
    """Reads CSS file and injects into Streamlit app."""
    try:
        with open(css_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except Exception as e:
        print(f"Error loading CSS: {e}")

def parse_json_safely(text: str) -> dict:
    """Extracts and parses JSON object from AI response text."""
    if not text:
        return {}
    
    # Remove markdown code fence if present
    cleaned = re.sub(r"^```json\s*", "", text.strip(), flags=re.MULTILINE)
    cleaned = re.sub(r"^```\s*", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"\s*```$", "", cleaned, flags=re.MULTILINE)
    
    try:
        return json.loads(cleaned)
    except Exception:
        # Fallback regex search for JSON block
        match = re.search(r"\{.*\}", cleaned, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except Exception:
                pass
        return {}

def call_gemini_api(system_instruction: str, user_prompt: str, api_key: str = None) -> str:
    """Executes a request against the Gemini Generative AI model."""
    key_to_use = api_key or config.GEMINI_API_KEY
    
    if GEMINI_SDK_AVAILABLE and key_to_use:
        try:
            genai.configure(api_key=key_to_use)
            model = genai.GenerativeModel(config.GEMINI_MODEL)
            prompt = f"System Instruction:\n{system_instruction}\n\nUser Request:\n{user_prompt}"
            response = model.generate_content(prompt)
            if response and response.text:
                return response.text
        except Exception as e:
            print(f"Gemini API Call Exception: {e}")
            
    return None
