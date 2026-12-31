import subprocess
from langchain_community.tools import tool


@tool
def open_app(app_name: str) -> str:
    """Open an installed desktop application."""

    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "vscode": "code",
    }

    if app_name.lower() not in apps:
        return "App not allowed or not found."

    subprocess.Popen(apps[app_name.lower()], shell=False)

    return f"Opening {app_name}"
