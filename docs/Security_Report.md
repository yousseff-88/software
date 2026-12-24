# Security report

**20 December 2026** • Scope limited to disposable copies of this local project with fictional data. These defensive application and database checks cover the three requested concerns. They do not certify deployment readiness.

## Access rules and evidence

| Test | Expected control | Observed |
|---|---|---|
| No session | Protect all course, export and teacher views | Five routes redirected to sign-in. |
| Incorrect password | No authenticated session | 401 and return to login. The stored value was a password hash. |
| Student grade change | Only teachers can save marks | 403. The original 84 remained and no extra audit event appeared. |
| Wrong role or owner | Protect teacher features and another learner's activity | Reports, export, tools, unavailable course, enrollment and another student's completion returned 403. |
| Missing form token | Reject a write without the session token | 400 and no grade change. |
| Invalid data | Validate the mark in two places and check references | The app refused 110. SQLite refused 110 and a missing student reference. |
| Unconfirmed data transfer | No GPT call without explicit confirmation | The simulated network function received zero calls. |

All seven tests passed. See `tests/test_project.py`, class Security, and `evidence/test-results.txt`. The integration test also verifies the teacher, old score and new score stored after a legitimate change.

## Controls and limitations

The server loads each role from SQLite, limits student queries to their own ID, checks teacher permissions on write, validates whole marks, binds SQL values and writes the mark and history in the same transaction. Passwords use Werkzeug hashing. A signed session with HttpOnly and SameSite cookies is paired with a random form token. The logger prints endpoints, status codes and timing. The export excludes accounts, names and comments. IDs and scores remain sensitive.

| Remaining risk | Priority | Before real use |
|---|---|---|
| Published demo passwords and a shared student password | High | Keep local. Provision unique accounts, reset flows, rate controls and HTTPS before deployment. |
| One teacher role covers all courses | High for multiple teachers | Introduce assigned instructor records and test each class boundary. |
| A person with file access could alter SQLite or history | High | Restrict filesystem access, back up and restore-test data, use independently protected audit storage. |
| Comments may contain personal details | High | Use only synthetic notes. Review and redact all input, obtain institutional approval before a real transfer. |
| Two teachers could overwrite the same mark | Medium | Use a revision check for simultaneous writers. |

The app can reject unauthorized requests. It cannot prevent a person who knows the public teacher password from signing in as that demo teacher.
