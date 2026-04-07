import tools


def execute_plan(plan):
    data = None

    for step in plan["steps"]:
        action = step.get("action")

        tool = tools.tool_mapping.get(action)

        if not tool:
            return f"Unknown action: {action}"

        print(f"Running: {action} on {step.get('target')}")

        data = tool(data, step)

    return data
