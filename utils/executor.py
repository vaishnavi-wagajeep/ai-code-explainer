import io
import contextlib

def run_code(code):

    output = io.StringIO()

    try:
        with contextlib.redirect_stdout(output):
            exec(code)

        return output.getvalue()

    except Exception as e:
        return f"❌ Error:\n{str(e)}"