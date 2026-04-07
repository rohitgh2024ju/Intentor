import llm
import tools


def validate_plan(plan):
    if "steps" not in plan:
        return "Invalid plan format."

    for step in plan["steps"]:
        action = step.get("action")

        if action == "other":
            return "Unsupported request."

    return None
