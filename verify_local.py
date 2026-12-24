"""Collect real local evidence. Every database used by these tests is disposable."""

import hashlib
import json
import os
import platform
import shutil
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
import threading
import urllib.request
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from waitress import create_server

from app import ROOT, create_app

os.chdir(ROOT)
PY = sys.executable
NOW = datetime.now().astimezone()
OUT = ROOT / "out" / ("checks-" + NOW.strftime("%Y%m%d-%H%M%S-") + uuid4().hex[:5])
OUT.mkdir(parents=True)
checks = []
summary = OUT / "RESULTS.txt"
summary.write_text(
    f"EduTrack local verification | {NOW.isoformat(timespec='seconds')}\n"
    f"{platform.system()} {platform.version()} | Python {platform.python_version()} "
    f"| SQLite {sqlite3.sqlite_version}\n",
    encoding="utf-8",
)


def record(task, status):
    print(f"{task}  {status}", flush=True)
    with summary.open("a", encoding="utf-8") as f:
        f.write(f"{task}  {status}\n")
    checks.append(status)


def command(file, args, timeout=200):
    with (OUT / file).open("w", encoding="utf-8") as log:
        try:
            code = subprocess.run(
                args, stdout=log, stderr=subprocess.STDOUT, timeout=timeout, check=False
            ).returncode
        except (OSError, subprocess.TimeoutExpired) as e:
            log.write(str(e))
            return False
    return code == 0


def jmeter():
    # Use a standard JMeter installation if supplied. Otherwise check the official
    # archive before unpacking it to a project-local cache. Never change PATH.
    home = Path(os.getenv("JMETER_HOME", ROOT / "out/apache-jmeter-5.6.3"))
    jar = home / "bin/ApacheJMeter.jar"
    if jar.exists():
        return jar
    if os.getenv("JMETER_HOME"):
        raise ValueError("Check JMETER_HOME. It should contain the bin folder.")
    path = ROOT / "out/jmeter.tgz"
    sha = "5978a1a35edb5a7d428e270564ff49d2b1b257a65e17a759d259a9283fc17093e522fe46f474a043864aea6910683486340706d745fcdf3db1505fd71e689083"
    print("Downloading Apache JMeter 5.6.3 into out/...", flush=True)
    url = "https://archive.apache.org/dist/jmeter/binaries/apache-jmeter-5.6.3.tgz"
    with urllib.request.urlopen(url, timeout=100) as stream, path.open("wb") as f:
        shutil.copyfileobj(stream, f)
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha512").hexdigest() != sha:
            raise ValueError("Archive failed checksum verification.")
    with tarfile.open(path) as archive:
        archive.extractall(path.parent, filter="data")
    return jar


def check_load(port):
    if not shutil.which("java"):
        record("JMeter", "SKIPPED - Java not on PATH")
        return
    try:
        jar = jmeter()
    except (OSError, ValueError, tarfile.TarError) as e:
        record("JMeter", "SKIPPED - " + str(e))
        return
    command("java.txt", ["java", "-version"])
    ok = command(
        "jmeter.txt",
        [
            "java",
            "-jar",
            jar,
            "-n",
            "-t",
            "tests/edutrack.jmx",
            "-Jport=" + str(port),
            "-l",
            OUT / "load.jtl",
            "-j",
            OUT / "jmeter.log",
        ],
    )
    if ok:
        ok = command("load-summary.txt", [PY, "tests/check_load.py", OUT / "load.jtl"])
    record(
        "JMeter 110 requests",
        "PASS" if ok else "FAILED - check jmeter.txt and load-summary.txt",
    )


def check_browser():
    if not command(
        "selenium-setup.txt",
        [
            PY,
            "-m",
            "pip",
            "--disable-pip-version-check",
            "install",
            "-q",
            "-r",
            "requirements-test.txt",
        ],
    ):
        record("Selenium", "SKIPPED - check internet and selenium-setup.txt")
        return
    ok = command("selenium.txt", [PY, "tests/ui_selenium.py"])
    record("Selenium 5 checkpoints", "PASS" if ok else "FAILED - check Chrome and selenium.txt")


if __name__ == "__main__":
    basic = "--basic" in sys.argv
    print("Running Python tests...", flush=True)
    ok = command("tests.txt", [PY, "-m", "unittest", "discover", "-s", "tests", "-v"])
    record("Python tests", "PASS" if ok else "FAILED - see tests.txt")
    ok = command("practice.txt", [PY, "practice.py"])
    record("SQL, exports and offline examples", "PASS" if ok else "FAILED - see practice.txt")
    if not basic:
        print("Checking Chrome and Selenium...", flush=True)
        check_browser()
    with tempfile.TemporaryDirectory() as temp:
        app = create_app(Path(temp) / "test.sqlite")
        app.logger.disabled = True
        server = create_server(app, host="127.0.0.1", port=0, threads=6)
        worker = threading.Thread(target=server.run, daemon=True)
        worker.start()
        try:
            port = server.effective_port
            url = f"http://127.0.0.1:{port}/health"
            with urllib.request.urlopen(url, timeout=5) as r:
                ok = json.load(r).get("database") == "ready"
            record("Local health", "PASS" if ok else "FAILED")
            if not basic:
                print("Starting JMeter on a temporary classroom...", flush=True)
                check_load(port)
        finally:
            server.close()
            worker.join(timeout=5)
    if shutil.which("docker"):
        ok = command("compose.txt", ["docker", "compose", "config", "--quiet"])
        record("Docker Compose configuration", "PASS" if ok else "FAILED")
    else:
        record("Docker Compose configuration", "SKIPPED - Docker command unavailable")
    print("Your summary is in", summary)
    print("No GitHub push, Docker build or GPT call was made.")
    sys.exit(1 if any(s.startswith("FAILED") for s in checks) else 0)
