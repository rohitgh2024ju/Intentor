from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def intent_classifier(text):

    prompt = """
Decompose the user prompt into a sequence of structured steps.

Valid actions:
- summarize
- explain
- quiz
- read_file
- other

Action rules:
1. If the user asks to summarize text or a file → action = summarize
2. If the user asks to explain a concept → action = explain
3. If the user asks to generate quiz questions → action = quiz
4. If the user refers to reading a file → action = read_file
5. If the prompt does not match the above → action = other

Step rules:
- Break the user prompt into multiple steps if needed
- Maintain correct execution order
- Each step must represent ONE clear action
- If the request is simple, return only one step

Parameter extraction rules:
- "target" should contain ONLY the main topic or filename
- Remove filler words like "the", "a", "an", "file", "please", etc.
- If referring to a file, return ONLY the filename (example: info.txt)
- If referring to a topic, return ONLY the topic
- If no clear target, use empty string ""

Style rules:
- Extract style if mentioned (example: "brief", "2 lines", "simple")
- Otherwise set style to ""

Output format:
{
  "steps": [
    {
      "action": "...",
      "target": "...",
      "style": "..."
    }
  ]
}

Examples:

User prompt: summarize info.txt
Output:
{
  "steps": [
    {"action": "summarize", "target": "info.txt", "style": ""}
  ]
}

User prompt: explain torque in 2 lines
Output:
{
  "steps": [
    {"action": "explain", "target": "torque", "style": "2 lines"}
  ]
}

User prompt: create quiz about python lists
Output:
{
  "steps": [
    {"action": "quiz", "target": "python lists", "style": ""}
  ]
}

User prompt: read info.txt and summarize it
Output:
{
  "steps": [
    {"action": "read_file", "target": "info.txt", "style": ""},
    {"action": "summarize", "target": "info.txt", "style": ""}
  ]
}

User prompt: explain photosynthesis briefly and then quiz me
Output:
{
  "steps": [
    {"action": "explain", "target": "photosynthesis", "style": "brief"},
    {"action": "quiz", "target": "photosynthesis", "style": ""}
  ]
}

User prompt: hello how are you
Output:
{
  "steps": [
    {"action": "other", "target": "", "style": ""}
  ]
}

Return ONLY valid JSON.
Do not include explanations or extra text.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You classify user intent."},
            {"role": "user", "content": prompt},
            {"role": "user", "content": f"User prompt: {text}"},
        ],
        temperature=0.2,
        max_tokens=100,
    )

    content = response.choices[0].message.content.strip()

    try:
        return json.loads(content)
    except Exception:
        return {"action": "other", "target": "", "style": ""}


# -------- LLM TASK FUNCTIONS --------


def summarize_text(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Summarize clearly for CLI output."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_tokens=200,
    )
    return response.choices[0].message.content


def explain_text(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Explain clearly for beginners."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_tokens=200,
    )
    return response.choices[0].message.content


def generate_quiz(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Generate quiz questions."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_tokens=200,
    )
    return response.choices[0].message.content
