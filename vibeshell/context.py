# vibeshell/context.py
import os
import platform
import subprocess

def get_context():
    """Detect OS, shell, current directory, and enriched environment info."""
    context = {
        "os": platform.system(),
        "os_version": platform.version(),
        "cwd": os.getcwd(),
        "shell": os.environ.get("SHELL", os.environ.get("COMSPEC", "unknown")),
        "files": _get_files(),
        "recent_history": _get_recent_history(),
    }
    
    # Try to get more specific shell info
    if "bash" in context["shell"].lower():
        context["shell_version"] = _get_cmd_version(["bash", "--version"])
    elif "zsh" in context["shell"].lower():
        context["shell_version"] = _get_cmd_version(["zsh", "--version"])
    elif "powershell" in context["shell"].lower() or "pwsh" in context["shell"].lower():
        context["shell_version"] = _get_cmd_version(["pwsh", "-Version"]) or _get_cmd_version(["powershell", "-Version"])
    
    return context

def _get_files():
    """List up to 20 files in the current directory."""
    try:
        files = os.listdir(".")
        return files[:20]
    except Exception:
        return []

def _get_recent_history():
    """Attempt to get the last few commands from shell history."""
    # This is highly OS/shell dependent and often fails in non-interactive sessions
    # For now, we'll try a simple 'history' command if applicable
    try:
        if platform.system() != "Windows":
            # Unix-like
            result = subprocess.run(["history", "5"], capture_output=True, text=True, shell=True)
            return result.stdout.splitlines()
        else:
            # Windows PowerShell
            result = subprocess.run(["powershell", "-Command", "Get-History -Count 5"], capture_output=True, text=True)
            return result.stdout.splitlines()
    except Exception:
        return []

def _get_cmd_version(cmd):
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.splitlines()[0]
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
