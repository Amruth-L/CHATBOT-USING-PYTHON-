import os
from dotenv import load_dotenv
import streamlit as st
import requests

load_dotenv()

API_KEY = os.getenv('GOOGLE_API_KEY')
# Note: Ensure the model name matches the current API documentation
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

st.set_page_config(page_title="Gemini Chatbot", page_icon="💬")
st.title("💬 Gemini Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []
# Display chat history using native UI
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("What is on your mind?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # API Request
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    headers = {"Content-Type": "application/json"}

    with st.chat_message("assistant"):
        try:
            response = requests.post(API_URL, headers=headers, json=payload)
            response.raise_for_status()
            
            res_json = response.json()
            ai_response = res_json["candidates"][0]["content"]["parts"][0]["text"]
            
            st.markdown(ai_response)
            st.session_state.messages.append({"role": "assistant", "content": ai_response})
            
        except Exception as e:
            st.error(f"Error: {str(e)}")