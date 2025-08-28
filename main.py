import streamlit as st
import google.generativeai as genai


# Streamlit setup
st.set_page_config(page_title="Hackathon AI App", page_icon="🚀", layout="centered")

st.title("🚀 Hackathon AI Survival Kit")
st.write("A quick demo app powered by LLMs")

# api key and model
genai.configure(api_key="AIzaSyBeNqarO8E1O_8SKtqUqeGlhz1kkTQ64H0")
model = genai.GenerativeModel("gemini-1.5-flash")  


# app modes
mode = st.sidebar.selectbox(
    "Choose Mode",
    ["Chatbot", "Summarizer", "QnA", "Tutor", "Custom Prompt"]
)
#input
user_input = st.text_area("Enter your text / question:")

if st.button("Generate Response"):
    if user_input.strip() != "":
        with st.spinner("Thinking..."):
            
            # Build prompt depending on mode
            if mode == "Chatbot":
                prompt = f"You are a helpful chatbot. Answer: {user_input}"
            elif mode == "Summarizer":
                prompt = f"Summarize this in simple terms:\n\n{user_input}"
            elif mode == "QnA":
                prompt = f"Answer this question clearly:\n\n{user_input}"
            elif mode == "Tutor":
                prompt = f"You are a teacher. Explain this concept in simple words:\n\n{user_input}"
            else:
                prompt = user_input  # freeform

            response = model.generate_content(prompt)

        st.subheader("AI Response:")
        st.write(response.text)
    else:
        st.warning("Please enter some text first!")
