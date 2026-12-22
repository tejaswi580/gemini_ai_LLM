from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")
while True:
    prompt = input("you:: ")
    result = model.invoke(prompt)
    print(result.content)