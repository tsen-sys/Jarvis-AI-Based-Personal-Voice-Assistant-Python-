# agents/memory_store.py
# agents/memory_store.py

import json
import os
from threading import Lock

MEMORY_FILE = "memory.json"
_lock = Lock()


def load_memory():
    """Load memory entries from disk"""
    if not os.path.exists(MEMORY_FILE):
        return []

    with _lock:
        try:
            with open(MEMORY_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []


def save_memory(entries):
    """Persist memory entries to disk"""
    with _lock:
        with open(MEMORY_FILE, "w") as f:
            json.dump(entries, f, indent=2)
