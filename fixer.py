# agents/fixer.py

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


# Local LLM (deterministic for debugging)
llm = ChatOllama(
    model="llama3",
    temperature=0
)


def fix_code(code: str, error: str) -> str:
    """
    Uses a local LLM to fix broken Python code.
    Returns ONLY valid Python code.
    """

    print("\n🛠️ JARVIS LLM FIXER ACTIVATED")
    print("🔍 Error received:\n", error)

    prompt = f"""
You are JARVIS, an expert Python engineer and debugger.

The following Python program FAILED to run.

❌ ERROR TRACEBACK:
{error}

📄 BROKEN CODE:
{code}

Your task:
- Fix the code so it runs correctly
- Preserve the original intent
- Return ONLY valid Python code
- Do NOT include markdown
- Do NOT include explanations
- Do NOT include comments outside the code
"""

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    fixed_code = response.content.strip()

    # 🔒 Hard safety cleanup (LLMs sometimes add formatting)
    fixed_code = (
        fixed_code
        .replace("```python", "")
        .replace("```", "")
        .replace("<code>", "")
        .replace("</code>", "")
        .strip()
    )

    print("✅ JARVIS: LLM-generated fix ready")

    return fixed_code
