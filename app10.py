from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

template = ChatPromptTemplate([
    ('system', 'You are an essay writer. Write an essay about {animal} in exactly {lines} lines.'),
    ('user', 'Write an essay about {animal} in {lines} lines.')
])

animal = st.selectbox(
    "Choose an animal:",
    ["Lion", "Tiger", "Elephant", "Dog", "Cat", "Peacock"]
)

lines = st.number_input(
    "Enter number of lines:",
    min_value=1,
    max_value=50,
    value=10
)

if st.button("Generate Essay"):

    prompt = template.invoke({
        'animal': animal,
        'lines': lines
    })

    res = model.invoke(prompt)

    st.write("Your Essay:")
    st.write(res.content)