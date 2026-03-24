import ollama

def get_ai_response(code, model, task):

    system_prompt = f"""
You are a programming tutor.

Task: {task}

RULES:
- Keep explanation short
- Use bullet points
- No repetition

FORMAT:

📌 Language:
...

📖 Explanation:
...

🧩 Steps:
• ...
• ...
• ...

⚡ Concepts:
• ...
• ...

⏱️ Complexity:
• Time: ...
• Space: ...

🎯 Output:
• ...
"""

    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": code}
        ]
    )

    return response["message"]["content"]