from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b"
)

st.title("AI Q&A ChatBot")

query = st.chat_input("Ask anything")

if query:
    st.chat_message("user").write(query)

    response = llm.invoke(query)

    st.chat_message("assistant").write(response.content)