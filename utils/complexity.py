try:
    from radon.complexity import cc_visit
except:
    cc_visit = None


def analyze_complexity(code):
    if not code.strip():
        return []

    # If Radon not installed → fallback
    if not cc_visit:
        return fallback_complexity(code)

    try:
        results = cc_visit(code)

        # extract numeric complexity values
        values = [r.complexity for r in results]

        # if no functions → fallback
        if not values:
            return fallback_complexity(code)

        return values

    except:
        return fallback_complexity(code)


# 🔥 fallback (always works)
def fallback_complexity(code):
    lines = code.split("\n")
    values = []
    depth = 0

    for line in lines:
        stripped = line.strip()

        if "for " in stripped or "while " in stripped:
            depth += 1

        values.append(depth)

    return values