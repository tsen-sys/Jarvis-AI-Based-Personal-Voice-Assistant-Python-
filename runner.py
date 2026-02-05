# agents/runner.py

import subprocess
from typing import List, Dict


def run_commands(commands: List[str]) -> List[Dict]:
    """
    Runs shell commands safely and captures output
    """
    results = []

    for cmd in commands:
        print(f"\n▶️ Running command: {cmd}")

        try:
            process = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True
            )

            results.append({
                "command": cmd,
                "status": "success" if process.returncode == 0 else "error",
                "stdout": process.stdout,
                "stderr": process.stderr
            })

        except Exception as e:
            results.append({
                "command": cmd,
                "status": "exception",
                "stdout": "",
                "stderr": str(e)
            })

    return results


def run_python_file(path: str) -> Dict:
    """
    Runs a Python file and captures stdout/stderr
    """

    print(f"\n🐍 JARVIS: running Python file → {path}")

    try:
        result = subprocess.run(
            ["python3", path],
            capture_output=True,
            text=True
        )

        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }

    except Exception as e:
        return {
            "success": False,
            "stdout": "",
            "stderr": str(e),
            "returncode": -1
        }
