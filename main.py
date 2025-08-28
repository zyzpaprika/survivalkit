import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# use .env for api
load_dotenv()

# get api key from .env
api_key = os.getenv("GOOGLE_API_KEY") 
if not api_key:
    st.error("API key not found! Please set GOOGLE_API_KEY in your .env file.")
    st.stop()

# gemini setup
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

# streamlit setup
st.set_page_config(page_title="kit", page_icon="🙈", layout="centered")

st.title("Survival kit 🙈")
st.write("yappers welcome!")

# modes
mode = st.sidebar.selectbox(
    "Choose Mode",
    ["Chatbot", "Summarizer", "QnA", "Tutor", "Custom Prompt"]
)

# input
user_input = st.text_area("Enter your text:")

# generate button
if st.button("Generate Response"):
    if user_input.strip():
        with st.spinner("Thinking..."):
            # depends on mode
            if mode == "Chatbot":
                prompt = f"You are a helpful chatbot. Answer the following:\n\n{user_input}"
            elif mode == "Summarizer":
                prompt = f"Summarize this clearly in simple terms:\n\n{user_input}"
            elif mode == "QnA":
                prompt = f"Answer this question clearly:\n\n{user_input}"
            elif mode == "Tutor":
                prompt = f"Teach this concept in simple words with examples:\n\n{user_input}"
            else:
                prompt = user_input  

            try:
                response = model.generate_content(prompt)
                st.subheader("AI Response:")
                st.write(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter text!")
