# EduTrack Learning Management Mini-LMS

CCAS.4.3 Software Engineering • Project 4 • Online Learning and Student Performance

EduTrack lets a teacher record a mark and feedback, then lets the right student read them. It starts with eight fictional students, four courses, fifteen enrollments and fourteen grades. Each course has one short lesson. There is one current whole-number mark out of 100 per enrollment. Teachers can enroll existing students in the supplied courses. This local classroom project uses public sample credentials. Keep it on your computer and use fictional records.

## Windows shortcuts

- Double-click START_WINDOWS.bat to launch with a project-local Python environment. The first run collects 21 checks and setup notes in out/setup.txt.
- RUN_ALL_TESTS.bat runs the full verification. It needs internet for downloads, Chrome and Java. Results appear under out/checks-*/RESULTS.txt.
- CHECK_DOCKER.bat starts a separate Compose project to verify the container. Close the running app first.
- CHECK_GPT.bat offers a live evaluation with two potentially billable calls after confirmation. No key is stored in the source.
- See evidence/python314 for a second Linux run with Python 3.14.0. Docker configuration checks are separate from runtime evidence.

## First run

Use Python 3.12, 3.13 or 3.14 with SQLite 3.39+. Extract the whole archive first.

On Windows, double-click `START_WINDOWS.bat`. The complete distribution includes offline packages for ordinary 64-bit Windows CPython 3.12 to 3.14. The script tries pip online if those packages do not match. If double-clicking is unavailable, open Command Prompt in this folder and run

```bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python app.py
```

On Linux or macOS, use Terminal in the folder

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Visit [the local site](http://127.0.0.1:5000/). Keep the terminal open. Stop with Ctrl+C. In a later terminal activate the same environment before running Python commands. After using the Windows launcher, you can use `.venv\Scripts\activate.bat` from Command Prompt.

| Role | Username | Password | First task |
|---|---|---|---|
| Teacher | teacher | Teach123! | Open Database Systems and give Maya 87. |
| Student | maya | Learn123! | Find the new mark. Open Python Basics and mark the lesson complete. |
| Student without enrollment | hana | Learn123! | First enroll Hana in Data Analytics from the teacher account. |

The other student usernames are omar, lina, youssef, nora, adam and salma. Use the same demo student password. Sign out with the arrow by the account name before switching identities.

## How the pieces fit together

| File | Where to start |
|---|---|
| app.py | Read home, course, grade and complete. Each route handles one URL. |
| database.py | Follow setup, save_grade, log_event and export_zip. |
| sql/schema.sql | See the six tables, references and duplicate protection. |
| sql/reports.sql | Run the four reporting queries with `python practice.py`. |
| lessons.py | Change glossary entries here. Keep four terms per course. Course metadata is copied on the first start. |
| templates and static | HTML displays the data. CSS controls layout. DM Sans is bundled with its OFL license. |
| assistant.py | Read PROMPTS, local_quiz, local_summary, generate and validate. |
| tests | Python checks, Chrome browser test, JMeter plan and result checker. |
| evidence and examples | Original run logs, fictional SQL results, prompt examples and analytics exports. |
| docs | ER diagram, test report, security report, prompt log and team instructions. |

Only the first launch seeds `data/edutrack.sqlite`. To rehearse from scratch, stop the server and rename that file to an unused backup name before restarting. Keep the backup. To avoid changing anything, `python practice.py` uses a separate temporary database. It prints SQL results and writes examples to `out/`.

## Quiz generator and feedback summary

Sign in as teacher, open Teaching tools, choose a course and a task, then click Create draft. Offline mode rearranges glossary terms and counts repeated notes. No network call or key is needed. The GPT option uses the OpenAI Responses API through Python's standard library.

For live use, stop the running server, then run `python gpt_demo.py`. Enter your own key privately when prompted. Choose GPT API, check the material for personal details, confirm consent and submit. These calls can cost money. The model defaults to `gpt-5.4-mini`. You can override `OPENAI_MODEL` in the process environment. Keep credentials out of code, screenshots, commits and chat. A provider error never silently becomes an offline answer.

To log two real examples, run `python gpt_demo.py --log`. Confirm only if you accept two API calls. Use the generated `out/live-prompts.json` and the rubric in `docs/Prompt_Log.md`. The supplied logs are offline examples. The integration tests simulate the provider. Real model quality is still unverified.

## Run the checks

From an activated environment in the project folder

```sh
python -m unittest discover -s tests -v
python -m pip install -r requirements-test.txt
python tests/ui_selenium.py
```

The browser script needs Chrome and a compatible driver. Selenium Manager can obtain a driver when internet access is available. Set CHROME_BINARY and CHROMEDRIVER to the absolute paths of compatible binaries if needed. Tests use temporary databases. Do not use Python's -O option, which disables browser assertions.

For JMeter, leave `python app.py` running at the default port. Install Java and Apache JMeter 5.6.3. Use a second terminal with JMeter's bin folder on PATH in this directory. Use a fresh file name each time.

```sh
jmeter -n -t tests/edutrack.jmx -l my-run.jtl
python tests/check_load.py my-run.jtl
```

On Windows the command may be `jmeter.bat`. The plan runs only on 127.0.0.1. Check the included results without installing JMeter using `python tests/check_load.py evidence/load.jtl`.

## Docker and monitoring

With Docker Compose installed and port 5000 free, run `docker compose up --build -d`, then `docker compose ps`. Visit the same local address and [health check](http://127.0.0.1:5000/health). Follow logs with `docker compose logs -f web`. Press Ctrl+C to leave the log viewer. Run `docker compose down` to stop the container. The named classroom volume keeps its own database separate from the desktop launch. Docker and the hosted workflow were not run here.

## Common fixes

- If `py` is missing, install Python with its launcher, or use `python` in place of `py -3`.
- If Flask is missing, use `python -m pip install -r requirements.txt` after activating the environment.
- If port 5000 is busy, stop the first copy. Alternatively run `set PORT=5050` in Windows Command Prompt before `python app.py` and use http://127.0.0.1:5050/. Use `-Jport=5050` with JMeter.
- If RIGHT JOIN fails, check `python -c "import sqlite3; print(sqlite3.sqlite_version)"`. Use a Python installation with SQLite 3.39 or newer.
- A new session secret is generated at restart. Sign in again after restarting and refresh an expired form.
- For GitHub teamwork see `docs/Team_and_CI.md`. The archive contains local Git history. Real pull requests, team approval and hosted Actions results require your own repository.
- 
## Continuous Integration and Quality Assurance

EduTrack uses GitHub Actions to automatically verify
the application and its quality requirements.

The CI pipeline includes:

- Python automated testing
- Selenium user interface testing
- Docker container verification
- JMeter performance testing
- Automated collection of test evidence

The first GitHub Actions workflow completed successfully
on December 24, 2026, in 1 minute and 16 seconds.

## Git Branching Strategy

- main: Stable project version.
- feature/*: New features and improvements.
- fix/*: Bug fixes and security improvements.

Changes should be reviewed through pull requests
before being merged into the main branch.

