# shared/jarvis_runtime.py
from agents.memory_store import MemoryStore

memory = MemoryStore()
state = {
    "status": "booting",
    "last_task": None,
    "last_status": None,
    "confidence": None
}
