import streamlit as st
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")

if not GROQ_API_KEY:
    st.error("GROQ_API_KEY not found in .env file.")
    st.stop()

if not MODEL_NAME:
    st.error("MODEL_NAME not found in .env file.")
    st.stop()

st.set_page_config(page_title="Limitless AI", layout="wide")

# Premium UI styling
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at 20% 20%, #0f2027, #203a43, #2c5364);
    color: white;
}
.chat-container {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    padding: 20px;
    border-radius: 20px;
    margin-top: 20px;
}
.user-msg {
    background: rgba(0,150,255,0.3);
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 8px;
}
.ai-msg {
    background: rgba(255,255,255,0.1);
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)

st.title("🚀 Limitless AI")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def generate_response(prompt):
    try:
        url = "https://api.groq.com/openai/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": MODEL_NAME,
            "messages": [
                {"role": "system", "content": "You are a powerful AI assistant."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 500
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code == 429:
            return "Rate limit reached. Please wait and try again."

        if response.status_code != 200:
            return f"Error {response.status_code}: {response.text}"

        result = response.json()
        return result["choices"][0]["message"]["content"]

    except requests.exceptions.Timeout:
        return "Request timed out. Try again."

    except Exception as e:
        return f"Exception: {str(e)}"

user_input = st.text_input("Ask anything...")

if st.button("Send"):
    if user_input.strip():
        with st.spinner("Thinking..."):
            reply = generate_response(user_input)

        st.session_state.chat_history.append(("user", user_input))
        st.session_state.chat_history.append(("ai", reply))

st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for role, message in st.session_state.chat_history:
    if role == "user":
        st.markdown(f'<div class="user-msg">{message}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="ai-msg">{message}</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)