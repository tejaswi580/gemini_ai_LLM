from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

history=[]
while True:
    query=input('you::')
    prompt=[{'role':'user','content':query}]
    history.append(prompt)
    res=model.invoke(prompt)
    history.append(res)
    print('AI:: ',res.content)