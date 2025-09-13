import streamlit as st
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

st.title("🧞‍♂️ Gemini API Test")

# Test the actual function from app.py
try:
    from src.app import call_gemini_api
    
    st.success("✅ Successfully imported Gemini function from app.py")
    
    if st.button("Test Gemini API"):
        with st.spinner("Testing Gemini..."):
            test_prompt = "Hello! Can you help me with personal finance advice?"
            result = call_gemini_api(test_prompt)
            
            if "error" in result.lower():
                st.error(f"❌ Gemini API Error: {result}")
            else:
                st.success("✅ Gemini API is working!")
                st.write("**Response:**")
                st.write(result)
                
except ImportError as e:
    st.error(f"❌ Import error: {e}")
except Exception as e:
    st.error(f"❌ Error: {e}")

# Show API key status
api_key = os.getenv('GEMINI_API_KEY')
if api_key:
    st.info(f"✅ Gemini API Key: {api_key[:10]}...")
else:
    st.error("❌ No Gemini API Key found")