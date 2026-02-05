# agents/memory.py

# agents/memory.py

from agents.memory_store import load_memory, save_memory
from shared.memory_store import load_memory, append_memory, last_entry

class MemoryAgent:
    def remember(self, **entry):
        append_memory(entry)

    def all(self):
        return load_memory()

    def last(self):
        return last_entry()


class MemoryAgent:
    def __init__(self):
        self.entries = load_memory()

    def remember(self, **entry):
        self.entries.append(entry)
        save_memory(self.entries)

    def recall_similar(self, task: str):
        task_words = set(task.lower().split())
        results = []

        for entry in self.entries:
            past_words = set(entry.get("task", "").lower().split())
            if task_words & past_words:
                results.append(entry)

        return results

    def all(self):
        return self.entries

    def last(self):
        return self.entries[-1] if self.entries else None
