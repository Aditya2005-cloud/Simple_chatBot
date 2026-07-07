import os
import streamlit as st
from google import genai
from dotenv import load_dotenv, find_dotenv

# Load environment variables
load_dotenv(find_dotenv())

st.title("AI ChatBot (Python + Google GenAI + Streamlit)")

# Create client
cli = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

question = st.text_input("Enter your question")

if st.button("Click for Answer"):
    if question:
        response = cli.models.generate_content(
            model="gemini-2.5-flash",
            contents=question
        )
        st.write(response.text)
    else:
        st.warning("Please enter a question.")