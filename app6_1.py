
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

template = ChatPromptTemplate.from_messages([
    ('system', 'You are a savage stand-up comedian. You roast everyday situations with hilarious sarcasm, witty punchlines and creative humour. Keep it entertaining, but not cruel.'),
    ('user', 'Roast this situation in a funny way: {subject}')
])


prompt = template.invoke({
    'subject': 'Why Monday mornings are painful'
})

# Get response
res = model.invoke(prompt)

# Print output
print(res.content)
