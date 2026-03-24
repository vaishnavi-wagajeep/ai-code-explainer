def format_output(reply):

    # Remove duplicate headings
    if "###" in reply:
        reply = reply.split("###")[0]

    sections = ["📌", "📖", "🧩", "⚡", "⏱️", "🎯"]

    for sec in sections:
        reply = reply.replace(sec, f"\n\n{sec}")

    reply = reply.replace("• ", "\n• ")

    clean = []
    for line in reply.split("\n"):
        line = line.strip()
        if line:
            clean.append(line)

    return "\n".join(clean[:20])