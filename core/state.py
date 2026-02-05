# core/state.py

class JarvisState:
    def __init__(self):
        self.status = "BOOTING"
        self.current_intent = None
        self.current_plan = []
        self.logs = []

    def log(self, message):
        self.logs.append(message)
        if len(self.logs) > 50:
            self.logs.pop(0)


# SINGLE GLOBAL STATE
jarvis_state = JarvisState()
