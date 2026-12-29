"""Verify the Week 1 setup: Python, Git and (optional) Jupyter."""
import platform, shutil, subprocess, sys
from datetime import datetime

def version(command):
    if shutil.which(command[0]) is None:
        return "not installed"
    out = subprocess.run(command, capture_output=True, text=True)
    text = (out.stdout or out.stderr).strip()
    return text.splitlines()[0] if text else "found"

print("Setup check  ", datetime.now().strftime("%d-%m-%Y %H:%M"))
print("System       ", platform.system(), platform.release())
print("Python       ", sys.version.split()[0])
print("Git          ", version(["git", "--version"]))
print("Jupyter      ", version(["jupyter", "--version"]))
