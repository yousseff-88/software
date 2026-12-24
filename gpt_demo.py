"""Keep the key out of command history. Use fictional examples only."""

import os
import runpy
import sys
from getpass import getpass

if not os.getenv("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass("OpenAI API key (input hidden): ").strip()
if not os.environ["OPENAI_API_KEY"]:
    raise SystemExit("No key supplied. Run app.py for the offline demo.")
if "--log" in sys.argv:
    print("This sends two example requests to OpenAI and may cost money.")
    if input("Type YES to continue: ").strip() != "YES":
        raise SystemExit("Cancelled.")
    sys.argv = ["practice.py", "--live"]
    runpy.run_module("practice", run_name="__main__")
else:
    runpy.run_module("app", run_name="__main__")
