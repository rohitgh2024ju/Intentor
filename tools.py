import os
import llm


# -------- FILE TOOL --------


def read_file(filename):
    filepath = os.path.join("workspace", filename)

    if not os.path.exists(filepath):
        return None

    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def read_file_tool(input_data, step):
    content = read_file(step.get("target", ""))

    if not content:
        return "File not found."

    return content


# -------- PROMPT BUILDERS --------


def summarize_prompt(content, style):
    return f"""
Summarize the following text clearly and concisely.

Text:
{content}

Style:
{style}
"""


def explain_prompt(topic, style):
    return f"""
Explain the following topic clearly.

Topic:
{topic}

Style:
{style}

Rules:
- Follow user instructions
- Keep output clean (no markdown)
"""


def quiz_prompt(topic):
    return f"""
Create a quiz about:

{topic}

Rules:
- Exactly 5 questions
- No answers
- Numbered list
"""


# -------- TOOL WRAPPERS --------


def summarize_tool(input_data, step):
    text = input_data if input_data else step.get("target", "")
    prompt = summarize_prompt(text, step.get("style", ""))
    return llm.summarize_text(prompt)


def explain_tool(input_data, step):
    text = input_data if input_data else step.get("target", "")
    prompt = explain_prompt(text, step.get("style", ""))
    return llm.explain_text(prompt)


def quiz_tool(input_data, step):
    text = input_data if input_data else step.get("target", "")
    prompt = quiz_prompt(text)
    return llm.generate_quiz(prompt)


# -------- TOOL MAPPING --------

tool_mapping = {
    "read_file": read_file_tool,
    "summarize": summarize_tool,
    "explain": explain_tool,
    "quiz": quiz_tool,
}
