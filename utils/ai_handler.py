import ollama


# 🔹 Normal response (keep this as backup)
def get_ai_response(code, model, task):

    prompt = f"""
You are a programming tutor.

Task: {task}

Code:
{code}

⚠️ IMPORTANT:
- STRICTLY follow the format below
- DO NOT use **bold text**
- ONLY use the given emojis
- DO NOT change headings

Format:

📌 Language:
(write only language)

📖 Explanation:
(write explanation)

🧩 Steps:
• step 1
• step 2

⚡ Concepts:
• concept 1
• concept 2

⏱️ Complexity:
• Time:
• Space:

🎯 Output:
(write output)
"""

    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


# 🔥 NEW: Streaming response (ChatGPT-style)
def get_ai_response_stream(code, model, task):

    prompt = f"""
You are a programming tutor.

Task: {task}

Code:
{code}

⚠️ IMPORTANT:
- STRICTLY follow the format below
- DO NOT use **bold text**
- ONLY use the given emojis
- DO NOT change headings

Format:

📌 Language:
(write only language)

📖 Explanation:
(write explanation)

🧩 Steps:
• step 1
• step 2

⚡ Concepts:
• concept 1
• concept 2

⏱️ Complexity:
• Time:
• Space:

🎯 Output:
(write output)
"""

    stream = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        stream=True  # 🔥 enables streaming
    )

    # Yield response chunk by chunk
    for chunk in stream:
        if "message" in chunk and "content" in chunk["message"]:
            yield chunk["message"]["content"]