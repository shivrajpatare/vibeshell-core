# vibeshell/context.py
import os
import platform
import subprocess

def get_context():
    """Detect OS, shell, and current directory."""
    context = {
        "os": platform.system(),
        "os_version": platform.version(),
        "cwd": os.getcwd(),
        "shell": os.environ.get("SHELL", os.environ.get("COMSPEC", "unknown")),
    }
    
    # Try to get more specific shell info
    if "bash" in context["shell"].lower():
        context["shell_version"] = _get_cmd_version(["bash", "--version"])
    elif "zsh" in context["shell"].lower():
        context["shell_version"] = _get_cmd_version(["zsh", "--version"])
    elif "powershell" in context["shell"].lower() or "pwsh" in context["shell"].lower():
        context["shell_version"] = _get_cmd_version(["pwsh", "-Version"]) or _get_cmd_version(["powershell", "-Version"])
    
    return context

def _get_cmd_version(cmd):
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.splitlines()[0]
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
