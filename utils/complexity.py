try:
    from radon.complexity import cc_visit
except:
    cc_visit = None


def analyze_complexity(code):
    if not cc_visit:
        return "Radon not installed"

    try:
        results = cc_visit(code)

        output = []
        for r in results:
            output.append(f"{r.name} Complexity: {r.complexity}")

        return "\n".join(output) if output else "No functions"

    except:
        return "Error analyzing"