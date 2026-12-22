from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")
#prompt1 = [('system','behave like a java developer'),
 #          ('user','write a program to sort an array')] 
#prompt2 = [{'role':'system','content':'behave like a financial advisor '},
  #         {'role':'user','content':'give the proper planning to save money for Software employees '}]


#query = input('enter  your prompt')
#prompt3 = [{'role':'user','content':query}]



history = []
while True:
    query= input('enter your prompt:')
    history.append(query)
    result = model.invoke(history)
    history.append(result.content)
    print(history)

