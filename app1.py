
# Step 1: Import libraries
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

# Step 2: Load environment variables
load_dotenv()

# Step 3: Select Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.3
)

# Step 4: Create a detailed prompt
prompt = ChatPromptTemplate.from_template("""
Explain {topic} in simple English.

Follow this output format:

1. Introduction
   - Give a clear definition.

2. Explanation
   - Explain the concept step by step.
   - Use simple and understandable sentences.

""")

# Step 5: Create chain
chain = prompt | model

# Step 6: Generate output
result = chain.invoke({
    "topic": "Groq AI"
})

# Step 7: Display answer
print("\n========== GENERATED ANSWER ==========\n")

if isinstance(result.content, list):
    for block in result.content:
        if block.get("type") == "text":
            print(block["text"])
else:
    print(result.content)
