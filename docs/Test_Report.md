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
