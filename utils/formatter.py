def format_output(text):

    sections = [
        "📌 Language:",
        "📖 Explanation:",
        "🐞 Bugs (if any):",
        "🧩 Steps:",
        "⚡ Concepts:",
        "⏱️ Complexity:",
        "🎯 Output:",
        "💡 Fixed Code:"
    ]

    for sec in sections:
        text = text.replace(sec, f"\n\n{sec}\n")

    text = text.replace("• ", "\n• ")

    return text.strip()