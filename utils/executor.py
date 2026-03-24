import sys
import io

def run_code(code):
    try:
        old_stdout = sys.stdout
        sys.stdout = buffer = io.StringIO()

        exec(code)

        sys.stdout = old_stdout
        return buffer.getvalue()

    except Exception as e:
        return f"Error: {e}"