from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3",
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
You are JARVIS, an autonomous AI assistant.

User input:
{input}

Classify the intent into ONE of these:
- code
- web
- system
- chat

Explain intent briefly.
Return JSON only.
""")

def analyze_intent(user_input: str):
    response = llm.invoke(
        prompt.format_messages(input=user_input)
    )
    return response.content
