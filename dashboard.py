# ui/dashboard.py
from fastapi import FastAPI
from shared.state_store import load_state
from shared.memory_store import load_memory, last_entry
from shared.jarvis_runtime import memory, state

@app.get("/status")
def status():
    return state

@app.get("/memory")
def get_memory():
    return {
        "count": len(memory.all()),
        "entries": memory.all()
    }

@app.get("/confidence")
def confidence():
    return {"confidence": state["confidence"]}

app = FastAPI()

@app.get("/status")
def status():
    return load_state()

@app.get("/memory")
def memory():
    mem = load_memory()
    return {
        "count": len(mem),
        "entries": mem
    }

@app.get("/confidence")
def confidence():
    last = last_entry()
    return {
        "confidence": last.get("confidence") if last else None
    }
