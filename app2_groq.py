from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

st.title("LLM Application")

prompt = st.text_input("Enter your prompt")

if st.button("Submit"):
    if prompt:
        result = model.invoke(prompt)
        st.write(result.content)
    else:
        st.warning("Please enter a prompt")