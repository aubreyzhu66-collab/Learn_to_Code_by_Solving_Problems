"""Create local environment and install project dependencies."""
import sys
from pathlib import Path
import subprocess
import venv
import os

ROOT = Path(__file__).resolve().parent
if sys.version_info[:2] != (3, 10):
    raise SystemExit("Use Python 3.10 (Windows: py -3.10 setup_local.py; macOS: python3.10 setup_local.py)")
env = ROOT / ".venv"
exe = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
if not exe.is_file():
    venv.EnvBuilder(with_pip=True).create(env)
subprocess.run([str(exe), "-c", "import sys; assert sys.version_info[:2] == (3, 10)"], check=True)
subprocess.run([str(exe), "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")], check=True)
subprocess.run([str(exe), "-m", "pip", "check"], check=True)
print("Ready. In PyCharm select this existing interpreter:", exe)
