"""Open the local lab without a terminal window."""
import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path
from tkinter import messagebox

root = Path(__file__).resolve().parent
url = "http://127.0.0.1:5000/"

def ready():
    try:
        with urllib.request.urlopen(url, timeout=1) as response:
            return b"Campus Humor" in response.read()
    except (OSError, urllib.error.URLError):
        return False

if not ready():
    try:
        subprocess.Popen([sys.executable, str(root / "app.py")], cwd=root,
                         creationflags=subprocess.CREATE_NO_WINDOW,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError as error:
        messagebox.showerror("Campus Humor Lab", str(error))
        sys.exit(1)
    for _ in range(40):
        if ready():
            break
        time.sleep(0.5)
    else:
        messagebox.showerror("Campus Humor Lab", "The website could not start. See README.md for troubleshooting.")
        sys.exit(1)
webbrowser.open(url)
