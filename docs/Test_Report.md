# Verification and validation report

**20 December 2026** • Local Linux runner • Python 3.12.16 • SQLite 3.55.0 • Flask 3.1.3 • Waitress 3.0.2

The project brief specifies the types of testing. The thresholds below are classroom design choices. All records were fictional. No public host was tested.

## Functional tests

| Type | Example, expected outcome and observed result | Result |
|---|---|---|
| Unit | 0 and 100 accepted. Negative, fractional, empty and excessive marks refused. All four glossaries produce three matching keys each. Invalid draft shapes rejected. | 5/5 |
| Integration | SQL includes empty groups, export includes ten files, duplicated enrollment returns 409, grade and history agree. Two simulated API calls and timeout behavior checked. | 6/6 |
| Security | Authentication, ownership, write protection, token validation, database constraints and consent tested. | 7/7 |
| System | Health, logout, rendered pages, both local drafts and a course without feedback verified. | 2/2 |
| Acceptance | A teacher enrolls Hana in DA210 and records 93. Hana sees the feedback, and two clicks result in one completion. | 1/1 |

The automated acceptance scenario checks a user story. No instructor or classmate sign-off is claimed. Full output is in `evidence/test-results.txt`.

Selenium 4.39.0 with Chrome 145.0.7632.6 exercised five browser checkpoints. It changed 84 to 87, checked 81.4%, verified both offline tools, matched the student grade and confirmed lesson completion and denial of the reports page. All five passed. See `evidence/selenium.txt`.

## Performance

Apache JMeter 5.6.3 on Java 21 used five sessions on the local server with the same demo learner, a one-second ramp, a login form and sign-in per session, then ten dashboard and lesson pairs per session. Each repeated request had a 100 ms timer. Assertions checked expected page content. This tests concurrent reads and login. It does not measure concurrent grading, cloud latency or GPT response time.

| Request | Samples | Mean ms | p95 ms | Maximum ms |
|---|---:|---:|---:|---:|
| Login form | 5 | 11.4 | 42 | 42 |
| Sign in | 5 | 134.8 | 173 | 173 |
| Dashboard | 50 | 2.8 | 6 | 6 |
| Lesson | 50 | 2.5 | 4 | 7 |
| Total | 110 | 9.0 | 42 | 173 |

All 110 top-level samples succeeded and p95 met the local target of at most 1,000 ms. The 10 additional redirect lines in `evidence/load.jtl` are child records. The checker counts each parent once and uses nearest-rank p95. Reproduce the calculations with `python tests/check_load.py evidence/load.jtl`.

## Manual review compared with automation

During visual review the original single-line feedback input made longer notes difficult to read. It was changed to a resizable text area. Repeat the review by opening DB101 on a small and large screen, reading the note, and trying a long correction. Consider whether the next step makes sense. Automated checks compare exact outcomes repeatedly but cannot judge the educational value of that note.

Two issues found during verification were corrected. Sign-in now issues a new form token immediately. Selenium waits for navigation instead of checking the previous page. Both suites passed after the changes. Repeat all checks before release. A real GPT evaluation, team approval, Docker startup and hosted Actions execution remain external checks.

## Second run with Python 3.14.0

The repeat run on Linux with SQLite 3.50.4 passed the same 21 tests, five Chrome checks and 110 JMeter samples. The overall mean was 8.2 ms, p95 was 37 ms and the maximum was 148 ms. See evidence/python314 for raw logs. This uses the same Python release as the target Windows machine. No measurements are attributed to that computer. The unified test script skipped the Docker command. A standalone Compose validation, Hadolint and actionlint subsequently passed. These checks are recorded separately in config-checks.txt.

## Third run: Windows verification — 24 December 2026

The project was successfully tested on Windows using Python
3.14.0, SQLite 3.50.4, Chrome 159.0.8154.113 and Apache
JMeter 5.6.3.

### Automated functional and security testing

| Test category | Total | Passed | Failed |
|---|---:|---:|---:|
| Unit | 5 | 5 | 0 |
| Integration | 6 | 6 | 0 |
| Security | 7 | 7 | 0 |
| System | 2 | 2 | 0 |
| Acceptance | 1 | 1 | 0 |
| Total | 21 | 21 | 0 |

All 21 tests passed in 8.574 seconds.

### Selenium browser testing

All five browser checkpoints passed:

1. Teacher authentication and grade modification from 84 to 87.
2. Database Systems class average updated from 80.8% to 81.4%.
3. Offline quiz generation, answer reveal and feedback summarization.
4. Student views the updated grade without grade-editing permissions.
5. Student completes the Python lesson and is denied access to
   teacher reports.

### JMeter performance testing

| Request | Samples | Mean ms | p95 ms | Maximum ms |
|---|---:|---:|---:|---:|
| Login form | 5 | 60.6 | 275 | 275 |
| Sign in | 5 | 210.6 | 269 | 269 |
| Dashboard | 50 | 5.5 | 8 | 11 |
| Read lesson | 50 | 5.1 | 8 | 10 |
| Overall | 110 | 17.1 | 172 | 275 |

- Total requests: 110.
- Failed requests: 0.
- Error rate: 0%.
- Acceptance threshold: p95 at most 1000 ms.
- Final result: PASS.

### Docker and infrastructure verification

Docker version 29.10.2 was installed and verified on Windows.
The application image was successfully built, the container
started, and the health check returned database ready and
status ok. Docker Compose configuration validation also passed.

### Manual testing

Manual browser testing confirmed teacher and student dashboards,
grade updates, feedback visibility, course statistics,
incorrect-password rejection, restricted teacher reports,
lesson completion and CSV/JSON export generation.

The student received HTTP 403 Forbidden when attempting to
access teacher reports. Lesson completion increased from two
to three, and the updated Database Systems grade of 87% was
visible in the student workspace.

Logout redirection was observed, although a separate session
invalidation retest was not conclusively documented.

### Manual versus automated testing

| Criterion | Manual testing | Automated testing |
|---|---|---|
| Execution | Human interaction | Test scripts |
| Repeatability | Depends on tester | Consistent |
| Visual usability | Suitable for human review | Limited to programmed checks |
| Regression testing | More time-consuming | Efficient and repeatable |
| Performance testing | Limited | JMeter measures concurrent requests |
| Security testing | Manual access attempts | Repeatable authorization and integrity checks |

Both approaches were used to improve confidence in the
application.

### Big Data export verification

Ten files were generated: five CSV files and five JSON files
covering students, courses, enrollments, grades and activity.

The inspected grade exports contained 14 matching enrollment
IDs and scores, including the updated grade of 87.
Direct personal identifiers and feedback were excluded from
the inspected grade data.

### Continuous integration

The GitHub Actions CI workflow completed successfully.
The first pull request was merged and subsequently approved.
A second collaborative pull request is planned to demonstrate
approval before merging.

### Remaining limitations

Live GPT API verification remains pending because API credits
are unavailable. Mocked API tests and offline teaching tools
passed, but these are not evidence of successful live GPT
responses.

Testing was conducted using fictional classroom data in a
local environment. The results do not establish production
readiness or comprehensive penetration-testing coverage.

### Latest evidence locations

- out/checks-20261224-170915-c7210/RESULTS.txt
- out/checks-20261224-170915-c7210/tests.txt
- out/checks-20261224-170915-c7210/selenium.txt
- out/checks-20261224-170915-c7210/load-summary.txt
- out/checks-20261224-170915-c7210/load.jtl
- out/docker-check.txt

These paths refer to locally generated evidence on the
Windows test machine.

---

## Current status — 25 December 2026 (v1.1.0 development)

This update supersedes earlier status statements in the historical v1.0 documentation below. The original OpenAI-hosted API attempt was unsuccessful; the optional Groq integration now successfully generates live quiz and feedback drafts using the configured `openai/gpt-oss-120b` model. This is an OpenAI-developed open-weight model hosted by Groq, not the official OpenAI-hosted API. Instructor acceptance remains unconfirmed. Offline rules and the original OpenAI provider remain available. No silent fallback is used.

The development branch is `feature/groq-ai-integration`. The original v1.0.0 release remains intact. The new branch has not yet been approved, merged or released. Final academic report and presentation are not started.

### Fourth run — AI development branch, 25 December 2026

The clean branch baseline passed 21/21 tests. Ten mocked Groq backend tests were added, and all 31 tests passed after prompt refinement. The original 21 include seven security tests; the ten additional tests are not all security tests. Evidence: `../evidence/groq-integration/automated-tests.txt` and `refined-automated-tests.txt`.

Live Groq quiz and summary succeeded on fictional inputs, with no automatic fallback. Manual comparison scores were 80/100 and 90/100 before refinement, 100/100 and 98/100 after refinement. The initial isolated Docker container was healthy and offline quiz/summary worked. Dedicated Groq route security tests, post-refinement Docker rebuild and Selenium/JMeter subsequently passed. Hosted CI for the new branch remains pending. Earlier performance measurements apply only to their recorded environments. The v1.0.0 tagged artifact was independently tested (21/21); v1.1.0 is not released.

---

## Historical documentation — original assessment (20–24 December 2026)

The following original sections are retained for traceability. Their status tables, instructions and conclusions describe the earlier version; where they differ, the current update above takes precedence.


## Final verification update - 24 December 2026

### GitHub collaboration and continuous integration

The second collaborative pull request has now been completed.

| Verification item | Result |
|---|---|
| Feature branch | feature/testing-documentation |
| Pull request | PR #2 |
| Documentation commit | a06e73f |
| Collaborator | youssefhossam5805-eng |
| Review approval | Completed before merging |
| Automated CI checks | Passed |
| Merge commit | 685ba61 |
| Pull request status | Merged and closed |

Pull request evidence:

https://github.com/yousseff-88/software/pull/2

Continuous integration evidence:

https://github.com/yousseff-88/software/actions

This update supersedes the earlier statement that the
second collaborative pull request was still planned.

The approval concerned the documentation changes and
does not represent an independent review of the entire
application codebase.

### Additional Docker monitoring verification

The Docker application was successfully built and started
on Windows using the Python 3.14 base image.

| Verification item | Observed result |
|---|---|
| Container | manual_source-web-1 |
| Service | web |
| Container health | Healthy |
| Database | Ready |
| Health endpoint | HTTP 200 |
| Unauthenticated home request | HTTP 302 |
| Unauthenticated reports request | HTTP 302 |
| Login redirection | Passed |
| Application logging | Verified |

The health endpoint returned:

    {"database":"ready","status":"ok"}

Seven request log entries were examined.

| Monitoring metric | Result |
|---|---:|
| Observed requests | 7 |
| Minimum processing time | 0.7 ms |
| Mean processing time | 1.49 ms |
| Maximum processing time | 3.3 ms |
| Observed HTTP 500 responses | 0 |

These measurements represent a small local monitoring
sample and are separate from the JMeter performance test.

### Monitoring evidence

- evidence/docker-status.txt
- evidence/health-check.txt
- evidence/authentication-check.txt
- evidence/monitoring-logs.txt

Additional documentation:

- docs/Monitoring_Report.md
- docs/SQA_Plan.md
- docs/Agile_Scrum_Plan.md
- docs/Security_Report.md
- docs/Team_and_CI.md
- docs/Prompt_Log.md

### Final verification summary

| Testing or verification activity | Status |
|---|---|
| Unit testing | PASS - 5/5 |
| Integration testing | PASS - 6/6 |
| Security testing | PASS - 7/7 |
| System testing | PASS - 2/2 |
| Automated acceptance testing | PASS - 1/1 |
| Total automated Python tests | PASS - 21/21 |
| Selenium browser testing | PASS - 5/5 |
| Windows JMeter performance testing | PASS - 110/110 |
| Manual functional testing | Completed |
| CSV and JSON export verification | Completed |
| Docker runtime verification | PASS |
| Docker health monitoring | PASS |
| Application logging | Verified |
| GitHub Actions | PASS |
| Collaborative pull request approval | Completed |
| Live GPT API evaluation | Pending |

### Remaining limitations

Live GPT API verification remains pending because usable
API credits were unavailable during the verification attempt.

Offline generation and simulated API tests passed but do
not establish successful live GPT output.

The project has not undergone comprehensive independent
penetration testing or production deployment.

External monitoring dashboards, automated alerts and
long-term availability measurements are not implemented.

A tagged release artifact has not yet been verified.

Formal instructor acceptance remains pending.

### Final conclusion

The observed verification results demonstrate that the
EduTrack application satisfies the tested functional,
database, security and local performance requirements.

The project also demonstrates collaborative GitHub
development, automated continuous integration,
containerized execution and basic application monitoring.

All outstanding limitations are documented transparently.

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

### Final JMeter measurements

| Operation | Samples | Mean ms | p95 ms | Maximum ms |
|---|---:|---:|---:|---:|
| Login form | 5 | 67.2 | 295 | 295 |
| Sign in | 5 | 158.2 | 205 | 205 |
| Dashboard | 50 | 10.6 | 21 | 23 |
| Read lesson | 50 | 9.2 | 17 | 22 |
| Overall | 110 | 19.3 | 129 | 295 |

Evidence:

- `evidence/groq-integration/final-security-tests.txt`
- `evidence/groq-integration/final-selenium-tests.txt`
- `evidence/groq-integration/selenium-repeat-2.txt`
- `evidence/groq-integration/selenium-repeat-3.txt`
- `evidence/groq-integration/performance/load-results.jtl`
- `evidence/groq-integration/performance/performance-summary.txt`

Both JMeter and the results validation script returned exit code 0.
