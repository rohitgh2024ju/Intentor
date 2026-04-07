import llm
import controller
import agent
import os

print("Welcome to CLI version of Agentic AI Intentor")
print("Type anything. 'exit' to quit.\n")

while True:
    user_input = input("command > ").strip()

    if not user_input:
        print("AI Agent > command cannot be empty")
        continue

    if user_input.lower() == "exit":
        print("Goodbye.")
        break

    if user_input.lower() == "cls":
        os.system("cls")
        continue

    print("processing...\n")

    try:
        plan = llm.get_plan(user_input)
    except Exception as e:
        print("Planner error:", e)
        continue

    error = controller.validate_plan(plan)

    if error:
        print(f"AI Agent > {error}")
        continue

    response = agent.execute_plan(plan)

    print("\033[1mAI Agent\033[0m")
    print("────────")
    print(response)
    print()
