from core.brain import analyze_intent
from core.planner import create_plan

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Jarvis: Goodbye, sir.")
        break

    intent = analyze_intent(user_input)
    plan = create_plan(user_input)

    print("\nJarvis (Intent):", intent)
    print("\nJarvis (Plan):", plan)
