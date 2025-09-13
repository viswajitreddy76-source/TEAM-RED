import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

st.title("🧞‍♂️ FinanceGenie - Debug Page")

st.header("Environment Check")

# Check API keys
api_keys = {
    "HUGGINGFACE_API_KEY": os.getenv("HUGGINGFACE_API_KEY"),
    "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY"),
    "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
    "IBM_WATSON_API_KEY": os.getenv("IBM_WATSON_API_KEY")
}

for key_name, key_value in api_keys.items():
    if key_value:
        st.success(f"✅ {key_name}: Set ({key_value[:10]}...)")
    else:
        st.error(f"❌ {key_name}: Not set")

st.header("Test Functionality")

if st.button("Test Basic Functionality"):
    st.success("✅ Streamlit is working!")
    st.info("✅ Environment variables loaded")
    st.info("✅ App can start successfully")

st.header("Instructions")
st.markdown("""
### To fix the issues:

1. **Get a valid HuggingFace API key:**
   - Go to https://huggingface.co/settings/tokens
   - Create a new token
   - Replace the HUGGINGFACE_API_KEY in your .env file

2. **For IBM Granite models:**
   - IBM Granite models are hosted on HuggingFace
   - You need a valid HuggingFace API key to access them
   - No separate IBM Granite API key is needed

3. **For full functionality:**
   - Get API keys for the services you want to use
   - Update the .env file with your real API keys
""")