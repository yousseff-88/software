# EduTrack Learning Management Mini-LMS

**CCAS.4.3 Software Engineering**
**Project 4: Online Learning and Student Performance**
**Academic Year: 2026/2027**
**Version: 1.1.0 development (not released)**

---

## Current status — 25 December 2026 (v1.1.0 development)

This update supersedes earlier status statements in the historical v1.0 documentation below. The original OpenAI-hosted API attempt was unsuccessful; the optional Groq integration now successfully generates live quiz and feedback drafts using the configured `openai/gpt-oss-120b` model. This is an OpenAI-developed open-weight model hosted by Groq, not the official OpenAI-hosted API. Instructor acceptance remains unconfirmed. Offline rules and the original OpenAI provider remain available. No silent fallback is used.

The development branch is `feature/groq-ai-integration`. The original v1.0.0 release remains intact. The new branch has not yet been approved, merged or released. Final academic report and presentation are not started.

### Run the new AI tools on Windows

From the development project directory, activate the virtual environment and install requirements if needed:

```cmd
.venv\Scripts\activate
python -m pip install -r requirements.txt
python groq_demo.py
```

Enter the Groq key privately at the hidden prompt. Open http://127.0.0.1:5051, sign in as the demo teacher, open Teaching Tools, select the course and task, select Groq GPT-OSS, confirm the source material is safe to send, and create a draft. Review the result before educational use. Never commit API keys. Offline mode needs no key; the existing `python gpt_demo.py` launcher remains for OpenAI.

For a repeatable live evaluation, stop the local server and run `python groq_demo.py --log`. Enter the key privately and type YES only after reviewing the fictional input and provider allowance. This makes two external requests and writes `out/groq-live-prompts.json`; preserve existing logs before rerunning. No further live requests are required for the completed comparison. Provider limits and charges depend on the account.

Run `python -m unittest discover -s tests -v` for regression tests. The latest documented result is 41/41 passed. See [AI evaluation](evidence/groq-integration/prompt-evaluation.md) and [Prompt Log](docs/Prompt_Log.md).

For isolated offline Docker verification, use:

```cmd
set EDUTRACK_PORT=5052
set GROQ_API_KEY=
set OPENAI_API_KEY=
docker compose -p edutrack-ai-dev up -d --build --wait
curl -i http://127.0.0.1:5052/health
```

The initial integration container was healthy; a rebuild after prompt refinement and new CI execution remain pending. The original release v1.0.0 was published and its tagged CI artifact independently extracted and tested (21/21 tests). The new release v1.1.0 is planned, not published.

---

## Historical documentation — original assessment (20–24 December 2026)

The following original sections are retained for traceability. Their status tables, instructions and conclusions describe the earlier version; where they differ, the current update above takes precedence.


## 1. Project Overview

EduTrack is a web-based Learning Management System
designed to support online learning, student performance
tracking, academic assessment and teacher feedback.

The project demonstrates practical software engineering
concepts through a functional educational application.

It combines relational databases, web development,
Generative AI integration, software testing, security,
Agile planning, version control, continuous integration,
containerization and application monitoring.

The application is intended for academic demonstration
using fictional student information.

---

## 2. Project Status

| Component | Status |
|---|---|
| Application Development | Completed |
| Relational Database | Completed |
| SQL Queries and Reports | Completed |
| Student Dashboard | Verified |
| Teacher Dashboard | Verified |
| Grade Management | Verified |
| Learning Activity Tracking | Verified |
| CSV and JSON Export | Verified |
| GPT API Integration | Implemented |
| Offline Generation | Verified |
| Simulated GPT Testing | Passed |
| Live GPT Verification | Pending |
| Automated Python Testing | 21/21 Passed |
| Security Testing | 7/7 Passed |
| Selenium Testing | 5 Checkpoints Passed |
| JMeter Testing | 110 Samples |
| GitHub Repository | Published |
| Feature Branching | Verified |
| Pull Requests | 2 Merged |
| Collaborator Approval | Verified in PR #2 |
| GitHub Actions | Passed |
| Docker Deployment | Verified Locally |
| Health Monitoring | Verified |
| Application Logging | Verified |
| Agile and Scrum Planning | Documented |
| Software Quality Assurance | Documented |
| Production Deployment | Not Implemented |
| Tagged Release | Not Yet Verified |

The seven security tests are included in the
21 automated Python tests.

Live GPT verification remains pending because
usable API credits were unavailable.

---

## 3. Project Objectives

- Develop a functional learning management system.
- Manage students, courses and enrollments.
- Record academic grades and teacher feedback.
- Track student learning activities.
- Generate academic performance reports.
- Demonstrate relational database operations.
- Export structured data for Big Data analysis.
- Integrate Generative AI teaching tools.
- Apply Agile and Scrum planning practices.
- Demonstrate collaborative version control.
- Implement automated software testing.
- Apply defensive security controls.
- Demonstrate CI and container deployment.
- Monitor application health and request activity.

---

## 4. Main Features

### Teacher Features

- Secure teacher authentication.
- Teacher dashboard.
- View available courses.
- View enrolled students.
- Manage student enrollments.
- Record and update academic grades.
- Provide written feedback.
- View academic performance reports.
- Export analytics in CSV and JSON.
- Generate educational quiz drafts.
- Generate feedback summaries.

### Student Features

- Secure student authentication.
- Personalized student dashboard.
- View enrolled courses.
- Access learning material.
- View academic grades.
- Read teacher feedback.
- Mark lessons as completed.
- Track learning progress.

### System Features

- Relational database management.
- Role-based access control.
- Grade history recording.
- Database integrity constraints.
- Automated testing.
- Containerized execution.
- Health monitoring.
- Application request logging.

---

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML and CSS |
| Database | SQLite |
| Application Server | Waitress |
| AI Integration | OpenAI Responses API |
| Offline Generation | Python Rules |
| Version Control | Git |
| Repository Platform | GitHub |
| Continuous Integration | GitHub Actions |
| Containerization | Docker |
| Container Management | Docker Compose |
| Automated Testing | Python unittest |
| Browser Testing | Selenium |
| Performance Testing | Apache JMeter |
| Development Methodology | Agile and Scrum Planning |
| Development Environment | Windows 11 |

Python 3.12, 3.13 or 3.14 and SQLite 3.39+
are supported by the original project instructions.

---

## 6. System Architecture

    Teacher / Student
            |
            v
       Web Browser
            |
            v
       Flask Application
            |
       +----+------------------+
       |                       |
       v                       v
    SQLite Database       Teaching Tools
       |                       |
       v                 +-----+------+
    Academic Data        |            |
                         v            v
                    Offline Rules   GPT API

The application uses server-side authentication,
authorization and database operations.

The GPT integration is optional.

The main learning management functionality can operate
without a live external AI connection.

---

## 7. Database Design

EduTrack uses a relational SQLite database.

The database manages:

- User accounts.
- Students.
- Courses.
- Enrollments.
- Academic grades and feedback.
- Learning activity and history.

The original schema contains six tables.

Database relationships are enforced using primary keys,
foreign keys and integrity constraints.

The initial fictional demonstration dataset contains:

| Data Type | Initial Records |
|---|---:|
| Students | 8 |
| Courses | 4 |
| Enrollments | 15 |
| Grades | 14 |

Each course contains one short lesson.

Each enrollment supports one current whole-number
academic mark out of 100.

Record counts may change during demonstrations.

### Entity Relationship Diagram

See:

[EduTrack ERD](docs/EduTrack_ERD.pdf)

### Database Schema

See:

[Database Schema](sql/schema.sql)

---

## 8. SQL Requirements

The project demonstrates relational database operations
and analytical SQL queries.

Supported SQL concepts include:

- SELECT
- WHERE
- SUM
- AVG
- COUNT
- INNER JOIN
- LEFT JOIN
- RIGHT JOIN
- GROUP BY
- HAVING
- Primary keys
- Foreign keys
- Database constraints

Run the SQL practice demonstrations:

    python practice.py

The practice script uses a separate temporary database.

It prints SQL results and writes examples to out/.

The script does not modify the main classroom database.

SQL reporting queries:

[SQL Reports](sql/reports.sql)

---

## 9. Big Data Export

EduTrack supports structured analytics export.

Teachers can download a ZIP archive containing
CSV and JSON datasets.

The exported datasets include:

- Students
- Courses
- Enrollments
- Grades
- Activity

Each dataset is available in both CSV and JSON.

The export therefore contains ten data files.

The export was manually verified during Windows testing.

The grades CSV and JSON files contained matching
records in the observed export.

These files can support further analysis using:

- Python.
- Pandas.
- Microsoft Excel.
- Database tools.
- Big Data processing frameworks.

The project demonstrates data export preparation.
It does not implement a distributed Big Data platform.

Exported IDs and academic scores remain potentially
sensitive even when names are excluded.

---

## 10. Windows Shortcuts

| File | Purpose |
|---|---|
| START_WINDOWS.bat | Start the application |
| RUN_ALL_TESTS.bat | Run project verification |
| CHECK_DOCKER.bat | Verify Docker deployment |
| CHECK_GPT.bat | Attempt live GPT evaluation |

The Windows launcher prepares a project-local
Python environment.

The complete original distribution includes offline
packages for ordinary 64-bit Windows CPython
3.12 to 3.14.

The launcher can attempt online installation when
compatible offline packages are unavailable.

The GitHub source repository may not include
the original distribution's offline package cache.

---

## 11. Installation and First Run

### Windows

Extract the complete project archive or obtain
the project source files.

Open Command Prompt inside the project directory.

Create a virtual environment:

    python -m venv .venv

Activate the environment:

    .venv\Scripts\activate.bat

Install application dependencies:

    python -m pip install -r requirements.txt

Start the application:

    python app.py

Alternatively, double-click:

    START_WINDOWS.bat

Open the application:

http://127.0.0.1:5000/

Keep the application terminal open while using
the local website.

Stop the application with Ctrl+C.

### Linux or macOS

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python app.py

Open:

http://127.0.0.1:5000/

---

## 12. Demonstration Accounts

The application includes fictional classroom accounts.

| Role | Username | Demo Password |
|---|---|---|
| Teacher | teacher | Teach123! |
| Student | maya | Learn123! |
| Student without enrollment | hana | Learn123! |

Other fictional student usernames:

- omar
- lina
- youssef
- nora
- adam
- salma

These accounts use the same demonstration
student password.

### Security Warning

These are intentionally published demonstration
credentials.

They must never be used in a production environment.

Keep the application local and use fictional data.

---

## 13. Suggested Application Demonstration

### Teacher Demonstration

1. Sign in as teacher.
2. Open Database Systems.
3. View enrolled students.
4. Update Maya's grade to 87.
5. Add educational feedback.
6. Save the grade.
7. Open academic reports.
8. Export analytics.
9. Open Teaching tools.
10. Generate an offline quiz draft.

### Student Demonstration

1. Sign out of the teacher account.
2. Sign in as Maya.
3. Open the student dashboard.
4. View the updated academic grade.
5. Read teacher feedback.
6. Open Python Basics.
7. Complete the lesson.
8. Verify the updated learning progress.
9. Attempt to access the teacher reports page.
10. Observe the expected authorization rejection.

These are suggested demonstration steps.

The displayed grades and progress may differ
if the database was modified during previous runs.

---

## 14. Generative AI Integration

EduTrack implements two educational teaching tools:

1. Quiz generation.
2. Feedback summarization.

The teacher can select a course, choose a task
and create a draft.

### Offline Mode

Offline mode uses Python rules.

It does not require an external AI model,
internet access or API credits for generation.

Offline generation is not GPT-generated content.

### GPT API Mode

The live integration uses the OpenAI Responses API.

API endpoint:

    POST /v1/responses

The configured default model is:

    gpt-5.4-mini

The model can be overridden through OPENAI_MODEL.

The application uses task-specific prompts,
JSON output requirements, response validation
and explicit transfer confirmation.

The teacher must review generated content.

Generated drafts do not automatically modify
academic grades.

---

## 15. Prompt Engineering

The project applies:

- Role assignment.
- Task-specific instructions.
- Zero-shot task prompting.
- JSON formatting examples.
- Source grounding.
- Output constraints.
- Response structure validation.
- Human oversight.

### Offline Evaluation Results

| Criterion | Quiz | Summary |
|---|---:|---:|
| Format and length | 1 | 1 |
| Source accuracy | 1 | 1 |
| Privacy | 1 | 1 |
| Teaching value | 0 | 1 |
| Total | 3/4 | 4/4 |
| Percentage | 75% | 100% |

These scores apply to the original offline
examples, not live GPT responses.

See:

[Prompt Engineering Report](docs/Prompt_Log.md)

---

## 16. Live GPT Verification

The GPT API integration has been implemented.

Simulated API integration tests passed.

A live API execution was attempted during
Windows verification.

The application displayed:

    Draft failed. Check your model, key, credits
    or network. No fallback used.

The available API credit balance was $0.00.

Successful live GPT output was not obtained.

The exact provider error was not independently
established by the displayed message.

The project retains its original OpenAI integration.

Live evaluation remains pending.

### Future Live Verification

Stop the running application if necessary.

Activate the project virtual environment.

Run:

    python gpt_demo.py

For two logged evaluation requests:

    python gpt_demo.py --log

Alternatively, use:

    CHECK_GPT.bat

Enter an approved API key privately.

Live API requests may incur charges.

Never include credentials in source code,
screenshots, reports or GitHub commits.

A successful evaluation log is expected at:

    out/live-prompts.json

No successful live evaluation file is currently
claimed.

---

## 17. Software Testing

EduTrack includes multiple software testing levels.

### Automated Python Results

| Testing Category | Tests |
|---|---:|
| Unit Testing | 5 |
| Integration Testing | 6 |
| Security Testing | 7 |
| System Testing | 2 |
| Acceptance Testing | 1 |
| Total | 21 |

The Windows verification run reported:

    Ran 21 tests
    OK

All 21 tests passed.

### Execute Python Tests

    python -m unittest discover -s tests -v

### Full Windows Verification

    RUN_ALL_TESTS.bat

The full verification may require internet access,
Chrome, Java and other testing dependencies.

Results are written under:

    out/checks-*/RESULTS.txt

---

## 18. Selenium Browser Testing

Selenium verifies selected application behavior
through browser automation.

The documented browser verification contains
five successful checkpoints.

Install testing dependencies:

    python -m pip install -r requirements-test.txt

Run:

    python tests/ui_selenium.py

The browser script requires Chrome and a
compatible driver.

Selenium Manager can obtain a compatible driver
when internet access is available.

CHROME_BINARY and CHROMEDRIVER may be configured
when necessary.

Do not use Python's -O option because it
disables browser assertions.

---

## 19. JMeter Performance Testing

Apache JMeter is used for local application
performance verification.

The documented test contains 110 samples.

The original Linux test recorded:

| Metric | Result |
|---|---:|
| Samples | 110 |
| Mean Response Time | 9 ms |
| 95th Percentile | 42 ms |
| Maximum Response Time | 173 ms |

A separate Linux Python 3.14 verification recorded:

| Metric | Result |
|---|---:|
| Mean Response Time | 8.2 ms |
| 95th Percentile | 37 ms |
| Maximum Response Time | 148 ms |

These are historical environment-specific results.

They must not be presented as Windows measurements.

### Execute JMeter

Install Java and Apache JMeter 5.6.3.

Start the application at the default local port.

Open a second terminal.

Run:

    jmeter -n -t tests/edutrack.jmx -l my-run.jtl

Then:

    python tests/check_load.py my-run.jtl

On Windows, the command may be jmeter.bat.

Use a fresh output filename for each run.

The supplied test plan targets 127.0.0.1.

Existing results can be checked using:

    python tests/check_load.py evidence/load.jtl

---

## 20. Manual Testing

Manual Windows verification covered:

- Invalid login.
- Student dashboard.
- Academic grade display.
- Teacher feedback.
- Lesson completion.
- Learning progress updates.
- Restricted teacher reports.
- Teacher gradebook.
- Logout.
- CSV and JSON exports.

Manual testing complements automated verification.

Detailed results:

[Test Report](docs/Test_Report.md)

---

## 21. Security

EduTrack implements selected defensive application
and database security controls.

These include:

- Password hashing.
- Signed sessions.
- HttpOnly cookies.
- SameSite cookie configuration.
- Role-based access control.
- Student ownership verification.
- Parameterized SQL.
- Form token validation.
- Database integrity constraints.
- Transaction-based grade updates.
- Grade history recording.
- AI transfer confirmation.
- HTTP security headers.

### Automated Security Results

| Security Test | Result |
|---|---|
| Missing Session | PASS |
| Incorrect Password | PASS |
| Unauthorized Grade Modification | PASS |
| Wrong Role or Ownership | PASS |
| Missing Form Token | PASS |
| Invalid Database Values | PASS |
| Unconfirmed GPT Transfer | PASS |

All seven automated security tests passed.

This assessment is limited to the tested controls.

It is not a comprehensive penetration test
or production security certification.

See:

[Security Report](docs/Security_Report.md)

---

## 22. GitHub Repository

Project repository:

https://github.com/yousseff-88/software

| Property | Details |
|---|---|
| Owner | yousseff-88 |
| Repository | software |
| Main Branch | main |
| Visibility | Public |
| Collaborator | youssefhossam5805-eng |

The project demonstrates actual GitHub
collaboration through feature branches,
commits, pull requests, review and merging.

The initial automated publication attempt
encountered a network connectivity issue.

The source was subsequently published
through the GitHub web interface.

---

## 23. Git Branching and Collaboration

Actual feature branches:

    main
      |
      +-- feature/documentation
      |
      +-- feature/testing-documentation

### Pull Request 1

https://github.com/yousseff-88/software/pull/1

Status: Merged.

This pull request demonstrated branching,
documentation changes and merging.

It was merged before formal collaborator approval.

### Pull Request 2

https://github.com/yousseff-88/software/pull/2

Title:

    Add Windows verification and testing results

| Property | Result |
|---|---|
| Documentation Commit | a06e73f |
| Reviewer | youssefhossam5805-eng |
| Approval | Recorded |
| Automated Checks | Passed |
| Merge Conflicts | None reported |
| Merge Commit | 685ba61 |
| Status | Merged and Closed |

The second pull request demonstrated actual
collaborator approval before merging.

The review concerned documentation changes,
not an independent review of the entire codebase.

---

## 24. Continuous Integration and Delivery

EduTrack uses GitHub Actions.

Workflow:

    EduTrack CI and delivery

Configuration:

    .github/workflows/ci.yml

The workflow includes:

- Dependency installation.
- Automated Python tests.
- SQL practice verification.
- Selenium browser testing.
- Docker image building.
- Application health verification.
- JMeter performance testing.
- Test result checking.
- Artifact upload when configured.

An observed successful GitHub Actions run
completed in approximately 1 minute and 16 seconds.

PR #2 automated checks also passed.

GitHub Actions:

https://github.com/yousseff-88/software/actions

Continuous integration has been verified.

The project includes delivery-oriented configuration.

A tagged release artifact has not yet been verified.

Automatic public production deployment
has not been implemented.

---

## 25. Docker Deployment

EduTrack uses Docker and Docker Compose.

Infrastructure configuration:

- Dockerfile
- compose.yaml
- .dockerignore
- requirements.txt

### Start Docker Deployment

Ensure port 5000 is available.

Run:

    docker compose up -d --build

Verify:

    docker compose ps

Open:

http://127.0.0.1:5000/

### Actual Docker Verification

| Property | Result |
|---|---|
| Container | manual_source-web-1 |
| Service | web |
| Python Version | 3.14 |
| Container Status | Running |
| Health Status | Healthy |
| Host Address | 127.0.0.1 |
| Host Port | 5000 |
| Database Status | Ready |

Docker deployment was successfully verified
on Windows 11.

This is a local deployment, not a public
production deployment.

### Stop Docker Deployment

    docker compose down

The named classroom volume keeps its database
separate from the desktop application database.

Do not delete the volume unless intentionally
resetting its data.

---

## 26. Monitoring and Logging

EduTrack provides an application health endpoint.

    GET /health

Health check:

    curl -i http://127.0.0.1:5000/health

Observed result:

    HTTP/1.1 200 OK

    {"database":"ready","status":"ok"}

### Authentication Checks

    curl -I http://127.0.0.1:5000/

    curl -i http://127.0.0.1:5000/reports

Both unauthenticated requests returned HTTP 302
and redirected to /login.

### Application Logs

    docker compose logs --tail=30 web

The application records request timestamps,
HTTP methods, endpoint names, response codes
and processing times.

### Observed Monitoring Results

| Metric | Result |
|---|---:|
| Manual HTTP Checks Passed | 3/3 |
| Observed Log Requests | 7 |
| Minimum Processing Time | 0.7 ms |
| Mean Processing Time | 1.49 ms |
| Maximum Processing Time | 3.3 ms |
| HTTP 500 Responses | 0 |

These results describe a small local
monitoring sample, not a full load test.

External monitoring dashboards, automated
alerts and centralized logging are not implemented.

See:

[Monitoring Report](docs/Monitoring_Report.md)

---

## 27. Agile and Scrum Planning

EduTrack uses an Agile-inspired development
and project planning approach.

The proposed Scrum framework includes:

- Product backlog.
- Sprint planning.
- Task prioritization.
- Team responsibilities.
- Acceptance criteria.
- Sprint review.
- Retrospective.
- Continuous improvement.
- Definition of Done.

The project includes actual GitHub collaboration
evidence and a documented Scrum plan.

The proposed Scrum ceremonies should not be
presented as completed meetings without records.

See:

[Agile and Scrum Plan](docs/Agile_Scrum_Plan.md)

---

## 28. Software Quality Assurance

The project includes a Software Quality
Assurance framework covering:

- Functional requirements.
- Quality objectives.
- Test planning.
- Test coverage.
- Security verification.
- Performance verification.
- Risk assessment.
- Defect management.
- Review procedures.
- Quality gates.
- Monitoring.
- Requirements traceability.

The SQA document distinguishes actual
verification from proposed future controls.

See:

[SQA Plan](docs/SQA_Plan.md)

---

## 29. Project Structure

    EduTrack/
    |
    |-- app.py
    |-- assistant.py
    |-- database.py
    |-- lessons.py
    |-- practice.py
    |-- gpt_demo.py
    |-- launch.py
    |
    |-- templates/
    |-- static/
    |-- sql/
    |-- tests/
    |-- examples/
    |-- evidence/
    |-- docs/
    |
    |-- .github/
    |   |-- workflows/
    |       |-- ci.yml
    |
    |-- Dockerfile
    |-- compose.yaml
    |-- requirements.txt
    |-- requirements-test.txt
    |
    |-- START_WINDOWS.bat
    |-- RUN_ALL_TESTS.bat
    |-- CHECK_DOCKER.bat
    |-- CHECK_GPT.bat
    |
    |-- README.md

Runtime folders such as .venv, data and out
may be created during local execution.

Private runtime databases, credentials and
unnecessary generated files must not be published.

---

## 30. Source Code Guide

| File | Purpose |
|---|---|
| app.py | Application routes and authorization |
| database.py | Database operations and exports |
| assistant.py | Prompt and generation logic |
| lessons.py | Educational content |
| practice.py | SQL demonstrations |
| gpt_demo.py | GPT evaluation utility |
| sql/schema.sql | Database structure |
| sql/reports.sql | Analytical SQL queries |
| templates/ | Application HTML |
| static/ | Application styling |
| tests/ | Automated verification |
| examples/ | Demonstration data and prompts |
| evidence/ | Verification evidence |
| docs/ | Technical documentation |

---

## 31. Documentation

| Document | Link |
|---|---|
| Entity Relationship Diagram | [ERD](docs/EduTrack_ERD.pdf) |
| Testing Report | [Test Report](docs/Test_Report.md) |
| Security Assessment | [Security Report](docs/Security_Report.md) |
| Prompt Engineering | [Prompt Log](docs/Prompt_Log.md) |
| Team Collaboration and CI | [Team and CI](docs/Team_and_CI.md) |
| Agile and Scrum | [Agile Plan](docs/Agile_Scrum_Plan.md) |
| Software Quality Assurance | [SQA Plan](docs/SQA_Plan.md) |
| Monitoring and Logging | [Monitoring Report](docs/Monitoring_Report.md) |

New documentation links become available remotely
after the corresponding files are published.

---

## 32. Verification Evidence

| Evidence | File |
|---|---|
| Automated Python Tests | evidence/test-results.txt |
| Selenium Results | evidence/selenium.txt |
| JMeter Summary | evidence/load-summary.txt |
| JMeter Raw Results | evidence/load.jtl |
| Python 3.14 Verification | evidence/python314/ |
| Docker Status | evidence/docker-status.txt |
| Health Check | evidence/health-check.txt |
| Authentication Check | evidence/authentication-check.txt |
| Monitoring Logs | evidence/monitoring-logs.txt |
| GitHub Evidence | evidence/github/ |

Review evidence files for sensitive information
before publishing them to the public repository.

---

## 33. Troubleshooting

### Python Is Not Recognized

Install Python with its launcher or use python
instead of py -3 where appropriate.

### Flask Is Missing

Activate the virtual environment.

Run:

    python -m pip install -r requirements.txt

### Port 5000 Is Already in Use

Stop the existing application instance.

Inspect the port:

    netstat -ano | findstr :5000

Identify the listening process before stopping it.

Alternatively, for the desktop application:

    set PORT=5050
    python app.py

Open:

http://127.0.0.1:5050/

Use -Jport=5050 with JMeter when necessary.

### RIGHT JOIN Does Not Work

Check SQLite:

    python -c "import sqlite3; print(sqlite3.sqlite_version)"

SQLite 3.39 or newer is required.

### Session Expired

Sign in again and refresh the relevant form.

A new session secret may be generated at restart.

### Docker Startup Failure

Check Docker Desktop and ensure port 5000 is free.

Run:

    docker compose ps
    docker compose logs --tail=30 web

### GPT Draft Failure

Check the configured model, API credentials,
available credits and network connectivity.

Do not present offline results as live GPT outputs.

---

## 34. Database Reset and Demonstration Data

The first desktop application launch seeds:

    data/edutrack.sqlite

To rehearse from a fresh desktop database:

1. Stop the application.
2. Rename the database to an unused backup filename.
3. Keep the backup.
4. Restart the application.

Do not delete academic records unnecessarily.

Docker uses its own separate named database volume.

The SQL practice script uses a temporary database.

---

## 35. Current Limitations

- Live GPT output remains unverified.
- Available API credits were unavailable.
- Offline generation is rule-based.
- Published demo credentials are unsuitable
  for production.
- One teacher role covers all courses.
- Direct filesystem access could bypass
  application-level database controls.
- Comprehensive penetration testing was not performed.
- External monitoring and automated alerts
  are not implemented.
- Public production deployment is not implemented.
- A tagged release artifact remains unverified.
- Proposed Scrum ceremonies require actual records
  before they can be claimed as completed activities.

---

## 36. Future Improvements

Potential improvements include:

- Complete live GPT evaluation.
- Add unique production user credentials.
- Implement instructor-specific course permissions.
- Improve educational question complexity.
- Introduce advanced analytics.
- Improve database backup and recovery.
- Introduce concurrent grade update protection.
- Add centralized monitoring.
- Implement automated security alerts.
- Create a verified versioned release.
- Introduce production deployment when appropriate.

These are proposed improvements rather than
completed project features.

---

## 37. AI Usage Declaration

Generative AI assistance was used during project
development and preparation.

AI assistance supported:

- Software architecture.
- Source code development.
- Technical explanations.
- Troubleshooting.
- Testing documentation.
- Security documentation.
- Prompt engineering.
- Agile planning.
- Software Quality Assurance.
- Monitoring documentation.
- Report preparation.

Actual verification commands, GitHub activities
and collaborator review were performed through
the project environment.

The project team remains responsible for
understanding, reviewing, testing and presenting
the implementation.

Offline results, simulated API responses and
live GPT outputs are distinguished throughout
the documentation.

No successful live GPT response is claimed.

---

## 38. Final Conclusion

EduTrack demonstrates a functional educational
application supported by practical software
engineering concepts.

The project integrates relational databases,
SQL reporting, academic management, learning
activity tracking, structured data exports,
Generative AI integration, software testing,
security controls, GitHub collaboration,
continuous integration, Docker deployment
and application monitoring.

The verified results provide practical evidence
of the implemented functionality.

The remaining live GPT, production deployment
and release limitations are documented transparently.

---

---

## 39. Additional Operational Notes

### Windows Verification Utilities

- START_WINDOWS.bat collects initial verification
  results and setup notes in out/setup.txt.
- RUN_ALL_TESTS.bat saves verification results
  under out/checks-*/RESULTS.txt.
- Full verification may require internet access,
  Chrome and Java.
- CHECK_DOCKER.bat uses a separate Compose project.
  Stop the running desktop application first.
- CHECK_GPT.bat offers two potentially billable
  API calls after confirmation.

### Git Branching Policy

- main: Stable project version.
- feature/*: New features and improvements.
- fix/*: Bug fixes and security improvements.

Changes should be reviewed through pull requests
before merging into main.

The feature/final-documentation branch was created
from the current main branch on December 24, 2026.

### Original Distribution

The original project distribution contains local
Git history and supporting installation resources.

The public GitHub repository provides the published
source and actual collaboration evidence.

The DM Sans font is bundled with its OFL license.

### Windows Performance Verification

The Windows verification recorded:

| Metric | Result |
|---|---:|
| Automated Python tests | 21/21 |
| Python test execution time | 8.574 seconds |
| Selenium checkpoints | 5/5 |
| JMeter requests | 110 |
| JMeter error rate | 0% |
| Mean response time | 17.1 ms |
| 95th percentile | 172 ms |
| Acceptance threshold | 1000 ms |
| Performance result | PASS |

See docs/Test_Report.md for detailed verification
results and environment-specific measurements.

Live GPT API evaluation remains pending.

These results apply to the tested classroom
environment and do not establish production readiness.

**Project:** EduTrack Learning Management Mini-LMS

**Course:** CCAS.4.3 Software Engineering

**Purpose:** Academic Demonstration

**Application Status:** Functional

**Automated Tests:** 21/21 Passed

**Security Tests:** 7/7 Passed

**GitHub CI:** Passed

**Docker:** Healthy During Verification

**Live GPT:** Pending

**Repository:**

https://github.com/yousseff-88/software

---

End of README

## Final local verification - 25 December 2026

The following results supersede earlier pending local verification
statements for v1.1.0 development. Historical v1.0.0 results are retained.

| Verification | Result |
|---|---|
| Original automated tests | 21/21 passed |
| Groq backend tests | 10/10 passed |
| Groq web integration tests | 10/10 passed |
| Total automated tests | 41/41 passed |
| Selenium browser checkpoints | 5/5 passed |
| Selenium repeat runs | Three consecutive successful runs |
| Docker container | Healthy |
| Database health check | Ready |
| JMeter samples | 110/110 successful |
| JMeter failed samples | 0 |
| Mean response time | 19.3 ms |
| Overall p95 response time | 129 ms |
| Maximum response time | 295 ms |
| Local p95 acceptance target | At most 1000 ms |
| Performance acceptance | PASS |

Selenium initially encountered a ChromeDriver document synchronization
error. Three subsequent complete runs passed without changing the test
assertions. Intermittent browser automation instability remains possible.

JMeter measured five separate local sessions using the same fictional
student account. It did not measure live AI latency, production capacity
or concurrent grade modifications.

Hosted CI execution, pull request approval, the v1.1.0 release and
independent release verification remain pending.

Groq hosts the OpenAI-developed GPT-OSS model. Instructor acceptance
of this alternative to the OpenAI-hosted API remains unconfirmed.

### Latest development verification

The current development branch has completed local functional,
security, browser and performance verification.

See `evidence/groq-integration/` for supporting evidence.
