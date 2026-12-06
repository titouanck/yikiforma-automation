import pathlib
import venv
import subprocess

BASE_DIR_PATH = pathlib.Path(__file__).resolve().parent
VENV_DIR = BASE_DIR_PATH / ".venv"
PYTHON_EXECUTABLE = VENV_DIR / "bin/python"

print(PYTHON_EXECUTABLE, end="")
if PYTHON_EXECUTABLE.exists():
    print(" already exist.")
else:
    print(" doesn't exist. Creating...")
    venv.create(VENV_DIR, with_pip=True)

print("Python version: ", end="", flush=True)
subprocess.run([PYTHON_EXECUTABLE, "--version"], check=True)

print("Installing requirements using requirements.txt")
subprocess.run([PYTHON_EXECUTABLE, "-m", "pip", "install", "-r", BASE_DIR_PATH / "requirements.txt"], check=True)

print("Checking chromium installation...")
subprocess.run([PYTHON_EXECUTABLE, "-m", "playwright", "install", "chromium"], check=True)