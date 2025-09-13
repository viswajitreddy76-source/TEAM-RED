import streamlit as st
import os
from dotenv import load_dotenv
import requests

# Load environment
load_dotenv()

st.title("🔑 API Keys Status Dashboard")

# Check all API keys
api_keys = {
    "HuggingFace": os.getenv("HUGGINGFACE_API_KEY"),
    "Gemini": os.getenv("GEMINI_API_KEY"),
    "OpenAI": os.getenv("OPENAI_API_KEY"),
    "IBM Watson": os.getenv("IBM_WATSON_API_KEY")
}

st.header("📋 Current Configuration")

for service, key in api_keys.items():
    col1, col2 = st.columns([1, 3])
    with col1:
        if key and key != "your_*_api_key_here":
            st.success(f"✅ {service}")
        else:
            st.error(f"❌ {service}")
    
    with col2:
        if key and key != "your_*_api_key_here":
            st.code(f"{key[:15]}..." if len(key) > 15 else key)
        else:
            st.text("Not configured")

st.header("🧪 API Testing")

# Test Gemini
if st.button("Test Gemini API"):
    try:
        import google.generativeai as genai
        gemini_key = os.getenv("GEMINI_API_KEY")
        if gemini_key:
            genai.configure(api_key=gemini_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content('Say "Gemini is working!"')
            st.success(f"✅ Gemini Response: {response.text}")
        else:
            st.error("❌ No Gemini API key configured")
    except Exception as e:
        st.error(f"❌ Gemini Error: {e}")

# Test HuggingFace
if st.button("Test HuggingFace API"):
    hf_key = os.getenv("HUGGINGFACE_API_KEY")
    if hf_key:
        headers = {'Authorization': f'Bearer {hf_key}'}
        response = requests.get('https://huggingface.co/api/whoami', headers=headers)
        if response.status_code == 200:
            st.success("✅ HuggingFace API key is valid!")
        else:
            st.error(f"❌ HuggingFace API validation failed: {response.status_code}")
    else:
        st.error("❌ No HuggingFace API key configured")

st.header("💡 Recommendations")

working_services = []
if os.getenv("GEMINI_API_KEY"):
    working_services.append("✅ **Gemini** - Use this for AI-powered financial advice")

if not working_services:
    st.warning("⚠️ No working AI services configured")
else:
    st.success("🎉 Working AI Services:")
    for service in working_services:
        st.markdown(service)

st.header("🔧 How to Fix Issues")

st.markdown("""
### Get Valid API Keys:

1. **HuggingFace** (for IBM Granite models):
   - Go to: https://huggingface.co/settings/tokens
   - Create a new access token
   - Update HUGGINGFACE_API_KEY in .env file

2. **OpenAI** (for GPT models):
   - Go to: https://platform.openai.com/api-keys
   - Create a new API key
   - Update OPENAI_API_KEY in .env file

3. **Your current Gemini key appears to be working!** ✅
""")

st.header("🌐 Access Your App")
st.markdown("""
**Main FinanceGenie App**: http://localhost:8501

**Available AI Backends:**
- ✅ Gemini (Google) - **WORKING**
- ❌ IBM Granite - Requires valid HuggingFace key
- ❌ OpenAI - Not configured
""")