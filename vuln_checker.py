import subprocess
import sys

def run_bandit_scan():
    try:
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "bandit",
                "-r",
                ".",
                "-x",
                "venv,__pycache__"
            ],
            capture_output=True,
            text=True
        )
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return f"Error running Bandit: {str(e)}"