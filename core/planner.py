from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3",
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
You are a task planning AI.

Goal:
{goal}

Break this into ordered executable steps.
Return JSON array only.
""")

def create_plan(goal: str):
    response = llm.invoke(
        prompt.format_messages(goal=goal)
    )
    return response.content
