import ollama


def build_prompt(code, task, history):

    context = "\n".join(
        [f"{m['role']}: {m['content']}" for m in history[-4:]]
    )

    if task == "Find Bugs":
        instruction = """
Find ALL bugs in the code.
Explain each bug clearly.
Then provide FULL corrected runnable code.
Do not give instructions — directly fix the code.
"""

    elif task == "Optimize Code":
        instruction = """
Optimize this code for performance and readability.
Refactor if needed.
Return improved full code.
Do not give suggestions only — give final optimized code.
"""

    else:
        instruction = "Explain this code clearly."

    return f"""
You are an expert programming tutor.

Conversation:
{context}

Task:
{instruction}

Code:
{code}

STRICT FORMAT:

📌 Language:
📖 Explanation:
🐞 Bugs (if any):
🧩 Steps:
⚡ Concepts:
⏱️ Complexity:
🎯 Output:
💡 Fixed Code:
"""


def get_ai_response_stream(code, model, task, history):

    try:
        prompt = build_prompt(code, task, history)

        stream = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            stream=True
        )

        for chunk in stream:
            if "message" in chunk:
                yield chunk["message"]["content"]

    except Exception as e:
        yield f"⚠️ {str(e)}"