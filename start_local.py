"""Beginner launcher. Packages and run logs stay inside this project."""

import os
import platform
import shutil
import sqlite3
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)
PY = ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
LOG = OUT / "setup.txt"


def say(line):
    print(line, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(args, required=True, quiet=False):
    result = subprocess.run(
        args,
        stdout=subprocess.PIPE,
        check=False,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    )
    if not quiet or result.returncode:
        # Avoid including the home directory when sharing setup diagnostics.
        text = result.stdout.replace(str(Path.home()), "~").replace(str(ROOT), ".")
        say(text.strip())
    if required and result.returncode:
        raise RuntimeError("A setup check failed. Read out/setup.txt for details.")
    return result.returncode


def prepare():
    LOG.write_text("", encoding="utf-8")
    say("EduTrack setup  |  " + datetime.now().astimezone().isoformat(timespec="seconds"))
    say(
        f"{platform.system()} {platform.version()}  |  Python {platform.python_version()}"
        f"  |  SQLite {sqlite3.sqlite_version}"
    )
    for exe in ("git", "code", "java", "docker"):
        say(exe + (" found" if shutil.which(exe) else " unavailable in this terminal"))
    if sys.version_info < (3, 12) or sqlite3.sqlite_version_info < (3, 39):
        raise RuntimeError("Use Python 3.12 to 3.14 with SQLite 3.39 or newer.")
    if not PY.exists():
        say("Creating a project-only Python environment...")
        run([sys.executable, "-m", "venv", ".venv", "--without-pip"])
    if run([PY, "-m", "pip", "--version"], required=False, quiet=True):
        say("Setting up pip inside .venv using Python's bundled installer.")
        run([PY, "-m", "ensurepip", "--upgrade"])
    run([PY, "-m", "pip", "--version"])
    install = [
        PY,
        "-m",
        "pip",
        "--disable-pip-version-check",
        "install",
        "-q",
        "-r",
        "requirements.txt",
    ]
    say("Checking Flask and Waitress...")
    offline = ROOT / "wheelhouse"
    if not offline.exists() or run(install + ["--no-index", "--find-links", offline], False):
        say("No matching offline package. Trying the Python package index.")
        run(install)
    run([PY, "-m", "pip", "check"])
    if not (ROOT / ".venv" / "checks-passed").exists():
        say("Running the first-start tests. This can take a few seconds.")
        run([PY, "-m", "unittest", "discover", "-s", "tests", "-v"])
        (ROOT / ".venv" / "checks-passed").touch()
    say("Setup passed. See out/setup.txt.")


if __name__ == "__main__":
    try:
        prepare()
        if "--setup-only" in sys.argv:
            sys.exit(0)
        if "--tests" in sys.argv:
            if "--basic" not in sys.argv:
                print("The full test run may download Selenium, a Chrome driver and JMeter.")
                print("Only local demo records are tested. No GPT requests will be made.")
            args = [PY, "verify_local.py"] + (["--basic"] if "--basic" in sys.argv else [])
            sys.exit(subprocess.call(args))
        if "--gpt" in sys.argv:
            sys.exit(subprocess.call([PY, "gpt_demo.py", "--log"]))
        say("Starting EduTrack. Sign in as teacher with Teach123! or maya with Learn123!")
        sys.exit(subprocess.call([PY, "launch.py"]))
    except (RuntimeError, OSError) as e:
        say(str(e))
        sys.exit(1)
    except KeyboardInterrupt:
        print("Stopped.")
