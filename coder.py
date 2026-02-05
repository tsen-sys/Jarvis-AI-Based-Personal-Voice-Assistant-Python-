import os
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3",
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
You are a senior backend engineer.

Given this task plan:
{plan}

Generate a FastAPI backend for a Todo app.

Requirements:
- Use FastAPI
- Use Pydantic models
- Use in-memory storage (list or dict)
- Include CRUD endpoints
- Output files in this format:

FILE: filename.py
<code>

Return ONLY code files. No explanation.
""")

def generate_code(plan: str, project_name: str = "todo_api"):
    response = llm.invoke(
        prompt.format_messages(plan=plan)
    )

    project_path = os.path.join("workspace", project_name)
    os.makedirs(project_path, exist_ok=True)

    current_file = None
    buffer = []

    for line in response.content.splitlines():
        if line.startswith("FILE:"):
            if current_file:
                _write_file(project_path, current_file, buffer)
            current_file = line.replace("FILE:", "").strip()
            buffer = []
        else:
            buffer.append(line)

    if current_file:
        _write_file(project_path, current_file, buffer)

    return project_path


def _write_file(base_path, filename, content_lines):
    file_path = os.path.join(base_path, filename)
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w") as f:
        f.write("\n".join(content_lines))
