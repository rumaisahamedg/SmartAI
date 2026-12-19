import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="SmartAI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize Gemini
if not API_KEY:
    st.error("Gemini API key not found. Configure your .env file.")
    st.stop()

client = genai.Client(api_key=API_KEY)

# Header
st.title("🤖 SmartAI Chatbot")
st.caption("Your personal AI assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                answer = response.text or "Sorry, I couldn't generate a response."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")