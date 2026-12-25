
"""Secure launcher for EduTrack with Groq GPT-OSS."""

import os
import runpy
import sys

from getpass import getpass


def main():

    key = os.getenv("GROQ_API_KEY", "").strip()

    if not key:

        key = getpass(
            "Enter your Groq API key: "
        ).strip()

    if not key:

        raise SystemExit(
            "No Groq API key entered."
        )

    os.environ["GROQ_API_KEY"] = key

    os.environ.setdefault(
        "GROQ_MODEL",
        "openai/gpt-oss-120b"
    )

    os.environ.setdefault(
        "PORT",
        "5051"
    )

    print("\nEduTrack AI configuration")
    print("-------------------------")
    print("Provider: Groq")
    print("Model:", os.environ["GROQ_MODEL"])
    print("API key: Configured securely")
    print("Port:", os.environ["PORT"])
    print("Offline mode: Available")
    print("Automatic fallback: Disabled")

    try:

        if "--log" in sys.argv:

            print("\nGroq live evaluation")
            print("--------------------")
            print("Task 1: Generate a quiz")
            print("Task 2: Summarize feedback")
            print("Dataset: Fictional records")
            print("Expected API requests: 2")
            print("Output: out/groq-live-prompts.json")
            print("Requests count toward your API limits.")

            confirmation = input(
                "\nType YES to continue: "
            ).strip()

            if confirmation != "YES":

                print("Evaluation cancelled.")
                return

            sys.argv = [
                "practice.py",
                "--live",
                "--provider",
                "groq"
            ]

            runpy.run_module(
                "practice",
                run_name="__main__"
            )

        else:

            runpy.run_module(
                "app",
                run_name="__main__"
            )

    finally:

        os.environ.pop(
            "GROQ_API_KEY",
            None
        )


if __name__ == "__main__":
    main()
