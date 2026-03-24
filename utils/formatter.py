def format_output(text):

    # Convert markdown to emoji format (backup)
    text = text.replace("**Language:**", "📌 Language:")
    text = text.replace("**Explanation:**", "📖 Explanation:")
    text = text.replace("**Steps:**", "🧩 Steps:")
    text = text.replace("**Concepts:**", "⚡ Concepts:")
    text = text.replace("**Complexity:**", "⏱️ Complexity:")
    text = text.replace("**Output:**", "🎯 Output:")

    # 🔥 ADD LINE BREAK AFTER EACH SECTION TITLE
    text = text.replace("📌 Language:", "\n\n📌 Language:\n")
    text = text.replace("📖 Explanation:", "\n\n📖 Explanation:\n")
    text = text.replace("🧩 Steps:", "\n\n🧩 Steps:\n")
    text = text.replace("⚡ Concepts:", "\n\n⚡ Concepts:\n")
    text = text.replace("⏱️ Complexity:", "\n\n⏱️ Complexity:\n")
    text = text.replace("🎯 Output:", "\n\n🎯 Output:\n")

    # Fix bullet points
    text = text.replace("• ", "\n• ")

    return text.strip()