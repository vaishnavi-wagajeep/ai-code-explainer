import subprocess
import tempfile
import os


def run_code(code, language):
    try:
        with tempfile.TemporaryDirectory() as tmpdir:

            if language == "python":
                file_path = os.path.join(tmpdir, "code.py")
                with open(file_path, "w") as f:
                    f.write(code)

                result = subprocess.run(
                    ["python", file_path],
                    capture_output=True,
                    text=True,
                    timeout=5
                )

            elif language == "java":
                file_path = os.path.join(tmpdir, "Main.java")
                with open(file_path, "w") as f:
                    f.write(code)

                subprocess.run(["javac", file_path], check=True)

                result = subprocess.run(
                    ["java", "-cp", tmpdir, "Main"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )

            elif language in ["cpp", "c"]:
                file_path = os.path.join(tmpdir, "code.cpp")
                exe_path = os.path.join(tmpdir, "a.out")

                with open(file_path, "w") as f:
                    f.write(code)

                subprocess.run(["g++", file_path, "-o", exe_path], check=True)

                result = subprocess.run(
                    [exe_path],
                    capture_output=True,
                    text=True,
                    timeout=5
                )

            else:
                return "⚠️ Language not supported."

            return result.stdout if result.stdout else result.stderr

    except subprocess.TimeoutExpired:
        return "⏱️ Execution timed out."

    except Exception as e:
        return f"⚠️ Error: {str(e)}"