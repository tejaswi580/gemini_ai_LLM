from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")
li=[]
while True:
    prompt = input("you:: ")
    li.append(prompt)
    result = model.invoke(prompt)
    li.append(result)
    print(result.content)