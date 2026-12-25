
"""Safe rehearsal using fictional records and optional AI providers."""

import argparse
import json
import os
import tempfile

from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile

from assistant import PROMPTS, generate
from database import ROOT, connect, export_zip, reports, setup
from lessons import LESSONS


parser = argparse.ArgumentParser()

parser.add_argument(
    "--live",
    action="store_true",
    help="Make two external AI requests using fictional data."
)

parser.add_argument(
    "--provider",
    choices=["openai", "groq"],
    default="openai",
    help="Select the external AI provider."
)

args = parser.parse_args()


# Check the selected provider configuration.

if args.live:

    key_name = (
        "GROQ_API_KEY"
        if args.provider == "groq"
        else "OPENAI_API_KEY"
    )

    if not os.getenv(key_name, "").strip():
        parser.error(
            f"Set {key_name} in your own terminal first."
        )


# Prepare output directory.

folder = ROOT / "out"
folder.mkdir(exist_ok=True)


# Use a temporary fictional database.
# The actual application database is not modified.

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
        for row in db.execute(
            """SELECT feedback FROM grades g
               JOIN enrollments e
               ON g.enrollment_id=e.id
               WHERE course_id=1
               ORDER BY e.id"""
        )
    ]

    db.close()


# Select provider, model and output file.

if not args.live:

    provider = "offline"
    source = "offline rules"
    file = folder / "offline-prompts.json"

elif args.provider == "groq":

    provider = "groq"

    source = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-120b"
    )

    file = folder / "groq-live-prompts.json"

else:

    provider = "openai"

    source = os.getenv(
        "OPENAI_MODEL",
        "gpt-5.4-mini"
    )

    file = folder / "live-prompts.json"


print("\nAI evaluation configuration")
print("---------------------------")
print("Provider:", provider)
print("Model:", source)
print("Live generation:", args.live)
print("Dataset: Fictional")
print("Automatic fallback: Disabled")
print("Output file:", file.name)


records = []

tasks = [
    ("quiz", LESSONS["DB101"][2]),
    ("summary", notes)
]


# Generate and record both educational tasks.

for kind, content in tasks:

    print(f"\nGenerating {kind}...")

    try:

        result = generate(
            kind,
            content,
            live=args.live,
            provider=args.provider
        )

    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        AttributeError
    ):

        raise SystemExit(
            "Draft failed. Check your model, key, "
            "credits or network. No fallback used."
        )

    records.append(
        {
            "timestamp_utc": datetime.now(
                timezone.utc
            ).isoformat(),

            "provider": provider,
            "source": source,
            "kind": kind,
            "live": args.live,
            "dataset": "fictional",

            "instructions": PROMPTS[kind],
            "input": content,
            "output": result,

            "validation": "passed",
            "teacher_review": "pending"
        }
    )

    print(f"{kind.capitalize()} generated successfully.")


# Save the completed evaluation.

file.write_text(
    json.dumps(
        records,
        indent=2,
        ensure_ascii=False
    ),
    encoding="utf-8"
)


print("\nEvaluation completed successfully.")
print("Generated drafts:", len(records))
print("Provider:", provider)
print("Model:", source)
print("Files saved to out/analytics and", file.name)
print("Teacher review is still required.")
