from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.header("Research Tool")
user_input = st.text_input("Enter your research query:")

if st.button:
    st.text("Some random text")