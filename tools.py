import datetime
import subprocess
import webbrowser

def get_current_time() -> str:
    """Returns the current local time and date."""
    return datetime.datetime.now().strftime("%d %B %Y, %I:%M %p")

def open_website(url: str) -> str:
    """Opens a website URL in the default browser."""
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    webbrowser.open(url)
    return f"Opened {url}"

def open_app(app_name: str) -> str:
    """Opens a Windows application like notepad or calc."""
    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "calc": "calc.exe",
    }
    cmd = apps.get(app_name.lower())
    if not cmd:
        return f"App '{app_name}' not configured."
    subprocess.Popen(cmd)
    return f"Opened {app_name}"