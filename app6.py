## prompt template

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

#templet=ChatPromptTemplate([('system','you are a fashion designer'),
                   # ('user','give the fashion tips for beginners on {subject}')])

template2 = ChatPromptTemplate.from_messages([
    ('system', 'You are a brilliant detective. Analyse every clue carefully and solve mysteries in an interesting way.'),
    ('user', 'Solve this mystery: {subject}')
])

prompt = template2.invoke({
    'subject': 'Someone entered my room, ate my chocolate and left no evidence. Who did it?'
})


#prompt=templet.invoke({'subject':'casual wear'})
res=model.invoke(prompt)
model.invoke(prompt)
print(res.content)

