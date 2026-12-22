from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

templet = ChatPromptTemplate([
    ('system', 'You are a translator. Translate the given text into {language}.'),
    ('user', '{query}')
])
choice = st.selectbox(
    "Choose an option:",
    ["Telugu", "Tamil", "Malyalam","Hindi"]
)

st.title("AI Translator")

inp = st.text_input("Enter your query")

if inp:
    prompt = templet.invoke({
        'language': choice,
        'query': inp
    })

    res = model.invoke(prompt)

    st.write("Translation:")
    st.write(res.content)