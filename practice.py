"""Safe rehearsal: use new fictional records every time. No changes to the web database."""

import argparse
import json
import os
import tempfile
from pathlib import Path
from zipfile import ZipFile

from assistant import PROMPTS, generate
from database import ROOT, connect, export_zip, reports, setup
from lessons import LESSONS

parser = argparse.ArgumentParser()
parser.add_argument(
    "--live", action="store_true", help="Make two billable GPT requests with fictional data."
)
args = parser.parse_args()
if args.live and not os.getenv("OPENAI_API_KEY"):
    parser.error("Set OPENAI_API_KEY in your own terminal first.")
folder = ROOT / "out"
folder.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as temp:
    path = Path(temp) / "practice.sqlite"
    setup(path)
    db = connect(path)
    for i, (head, rows) in enumerate(reports(db), 1):
        print(f"\nReport {i}")
        print(*head, sep=" | ")
        for row in rows:
            print(*row, sep=" | ")
    with ZipFile(export_zip(db)) as z:
        z.extractall(folder / "analytics")
    notes = [
        row[0]
        for row in db.execute("""SELECT feedback FROM grades g
             JOIN enrollments e ON g.enrollment_id=e.id
             WHERE course_id=1 ORDER BY e.id""")
    ]
    db.close()

source = os.getenv("OPENAI_MODEL", "gpt-5.4-mini") if args.live else "offline rules"
file = folder / ("live-prompts.json" if args.live else "offline-prompts.json")
records = []
for kind, content in [("quiz", LESSONS["DB101"][2]), ("summary", notes)]:
    try:
        result = generate(kind, content, args.live)
    except (OSError, ValueError, TypeError, KeyError):
        raise SystemExit(
            "Draft failed. Check your model, key, credits or network. No fallback used."
        )
    records.append(
        {
            "source": source,
            "kind": kind,
            "instructions": PROMPTS[kind],
            "input": content,
            "output": result,
        }
    )
    file.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
print("\nFiles saved to out/analytics and", file.name)
