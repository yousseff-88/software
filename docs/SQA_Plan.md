# EduTrack Learning Management Mini-LMS

## Software Quality Assurance (SQA) Plan

**Course:** CCAS.4.3 Software Engineering

**Project:** EduTrack Learning Management Mini-LMS

**Theme:** Online Learning and Student Performance

**Documentation date:** 24 December 2026


## Current status — 25 December 2026 (v1.1.0 development)

This update supersedes earlier status statements in the historical v1.0 documentation below. The original OpenAI-hosted API attempt was unsuccessful; the optional Groq integration now successfully generates live quiz and feedback drafts using the configured `openai/gpt-oss-120b` model. This is an OpenAI-developed open-weight model hosted by Groq, not the official OpenAI-hosted API. Instructor acceptance remains unconfirmed. Offline rules and the original OpenAI provider remain available. No silent fallback is used.

The development branch is `feature/groq-ai-integration`. The original v1.0.0 release remains intact. The new branch has not yet been approved, merged or released. Final academic report and presentation are not started.

### Updated quality gates

| Metric | Current evidence |
|---|---|
| Python regression tests | 41/41 passed |
| Live Groq tasks | Quiz and summary succeeded |
| Manual prompt comparison | 85% baseline; 99% refined; proposed target 95% |
| Dedicated Groq route security tests | Pending |
| Post-refinement Docker and CI checks | Pending |
| Instructor acceptance | Unconfirmed |

The earlier OpenAI credit blocker remains for that provider, but Groq enabled live evaluation. Residual risks include unsupported AI claims, provider limits, privacy, model changes and instructor acceptance. The manual score is not a production quality guarantee. Keep teacher review mandatory and require final regression, security, CI and peer approval before release.

---

## Historical documentation — original assessment (20–24 December 2026)

The following original sections are retained for traceability. Their status tables, instructions and conclusions describe the earlier version; where they differ, the current update above takes precedence.

## 1. Introduction

This Software Quality Assurance plan defines the quality objectives, verification procedures, review activities, risk management strategies and acceptance criteria for EduTrack.

The purpose is to ensure that the application satisfies its functional requirements and provides a reliable, secure, maintainable and user-friendly learning management system.

## 2. SQA Objectives

- Ensure that the application satisfies project requirements.

- Identify and correct software defects.

- Maintain accurate and consistent database records.

- Protect student grades and personal information.

- Prevent unauthorized access and grade manipulation.

- Ensure acceptable application performance.

- Support maintainability and portability.

- Maintain reproducible testing procedures.

- Improve software quality through continuous integration and peer reviews.

## 3. Quality Attributes

The following quality attributes are inspired by the ISO/IEC 25010 software quality model. Formal certification is not claimed.

| Quality Attribute | Description | EduTrack Implementation |
|---|---|---|
| Functional suitability | The software performs its required functions. | Enrollment, grading, feedback, reporting and lesson tracking. |
| Reliability | The application produces consistent results. | Automated tests, database constraints and transaction management. |
| Usability | The application is easy to understand and operate. | Clear dashboards, navigation, feedback messages and course cards. |
| Performance efficiency | The application responds within acceptable limits. | JMeter performance testing and response-time monitoring. |
| Security | Information is protected against unauthorized access. | Authentication, password hashing, role permissions and form tokens. |
| Maintainability | The application can be modified and tested easily. | Modular Python files, documentation and automated tests. |
| Portability | The application can operate in different environments. | Docker, Python and Windows startup scripts. |
| Compatibility | The application supports compatible environments and data formats. | Browser-based access and CSV/JSON exports. |
| Data integrity | Database records remain accurate and consistent. | Primary keys, foreign keys, validation and transactions. |
| Traceability | Important operations can be tracked. | Grade history, activity records and application logs. |

## 4. Quality Metrics and Acceptance Targets

The following thresholds are proposed classroom quality targets.

| Metric | Target | Current Assessment |
|---|---|---|
| Unit test success rate | 100% | 5/5 passed |
| Integration test success rate | 100% | 6/6 passed |
| Security test success rate | 100% | 7/7 passed |
| System test success rate | 100% | 2/2 passed |
| Acceptance test success rate | 100% | 1/1 passed |
| Total automated Python tests | 100% | 21/21 passed |
| Selenium checkpoints | 100% | 5/5 passed |
| JMeter request success rate | 100% | 110/110 successful |
| Performance p95 response time | At most 1000 ms | Passed in documented load tests |
| Unauthorized grade changes | Zero successful attempts in tested cases | Passed |
| Invalid grade acceptance | Zero in tested cases | Passed |
| CSV and JSON export | Ten expected files | Verified |
| Docker application health | Successful health response | Verified |
| GitHub CI checks | All required checks pass | Verified |
| Collaborative review | At least one approving review before merge | Verified in PR #2 |
| Live GPT output evaluation | Successful and evaluated API responses | Pending |

The results represent the tested classroom environment and do not guarantee production readiness.

## 5. SQA Responsibilities

| Role | Quality Responsibilities |
|---|---|
| Product Owner | Review requirements and acceptance criteria. |
| Scrum Master | Track quality-related blockers and coordinate improvements. |
| Developer | Implement requirements, correct defects and maintain code quality. |
| QA Engineer | Execute tests, record results and verify defect corrections. |
| Security Reviewer | Review authentication, permissions and database protection. |
| DevOps Engineer | Maintain CI/CD, Docker and application logging. |
| Peer Reviewer | Review proposed changes before approval and merging. |

These responsibilities represent the planned team structure. Actual contributions should be supported by repository and project evidence.

## 6. Verification and Validation Strategy

### 6.1 Unit Testing

Purpose:

Verify individual application functions independently.

Examples:

- Grade validation.

- Boundary values.

- Quiz draft validation.

- Feedback processing.

Result: 5 out of 5 tests passed.

### 6.2 Integration Testing

Purpose:

Verify communication between application components.

Examples:

- Database operations.

- Course enrollment.

- Grade and activity history consistency.

- Data export.

- Simulated GPT API communication.

Result: 6 out of 6 tests passed.

### 6.3 System Testing

Purpose:

Verify the complete application workflow.

Examples:

- Application health.

- Login and logout.

- Page rendering.

- Teaching tools.

Result: 2 out of 2 tests passed.

### 6.4 Acceptance Testing

Purpose:

Verify that the application satisfies user stories and functional requirements.

The automated acceptance scenario verifies enrollment, grade recording, student feedback visibility and lesson completion.

Result: 1 out of 1 automated acceptance test passed.

Formal instructor or end-user acceptance is not claimed.

### 6.5 Automated UI Testing

Tool: Selenium.

Test coverage:

- Browser navigation.

- Teacher grade updates.

- Student grade visibility.

- Teaching tools.

- Lesson completion.

- Access restrictions.

Result: All five documented browser checkpoints passed.

### 6.6 Performance Testing

Tool: Apache JMeter.

Test coverage:

- Concurrent user sessions.

- Login requests.

- Dashboard requests.

- Lesson requests.

- Response-time measurements.

Result: All 110 documented top-level requests succeeded.

The performance tests cover a limited classroom workload. Large-scale production traffic, concurrent grading and live GPT response times are outside the tested scope.

### 6.7 Security Testing

Security verification includes:

- Authentication testing.

- Unauthorized grade modification attempts.

- Role-based access testing.

- Ownership validation.

- Form token validation.

- Database constraint testing.

- API consent verification.

Result: 7 out of 7 security tests passed.

Testing was limited to the authorized local classroom application.

## 7. Manual Testing Compared with Automated Testing

| Factor | Manual Testing | Automated Testing |
|---|---|---|
| Execution | Performed by a person | Performed by test scripts |
| Speed | Slower for repeated scenarios | Faster for repeated scenarios |
| Consistency | Depends on the tester | Repeatable |
| Visual quality | Suitable for evaluating appearance | Limited to programmed checks |
| Educational feedback | Can evaluate meaning and usefulness | Can verify expected text and structure |
| Regression testing | Requires repeated manual work | Efficient through automation |
| Performance testing | Difficult to simulate concurrent users | Supported by JMeter |
| Security testing | Useful for exploratory checks | Useful for repeatable security assertions |

Both approaches are used because they address different quality concerns.

Manual verification demonstrated:

- Successful teacher login.

- Teacher dashboard access.

- Grade modification and feedback saving.

- SQL report generation.

- CSV and JSON export.

- Successful student login.

- Student grade and feedback visibility.

- Lesson completion.

- Updated student progress.

- Rejection of incorrect credentials.

- Rejection of student access to teacher reports.

## 8. Review Strategy

### 8.1 Requirements Review

Check that the application features correspond to the university project brief.

### 8.2 Database Review

Review:

- ERD relationships.

- Primary and foreign keys.

- Data validation.

- SQL queries.

- Database integrity.

- Exported data structures.

### 8.3 Code Review

Review proposed code changes for:

- Correctness.

- Readability.

- Maintainability.

- Security.

- Error handling.

- Test coverage.

- Exposure of sensitive information.

### 8.4 Documentation Review

Check that project documentation:

- Describes the actual implementation.

- Includes accurate test results.

- Identifies known limitations.

- Provides reproducible instructions.

- Does not claim unperformed activities.

### 8.5 Peer Review

GitHub pull requests support collaborative review.

Actual evidence:

Pull Request #2:

https://github.com/yousseff-88/software/pull/2

- A feature branch was created.

- Testing documentation was updated.

- A collaborator submitted an approving review.

- Automated CI checks passed.

- The pull request was merged into main.

Merge commit: 685ba61

This demonstrates a completed documentation review workflow. It does not independently establish that all application code received peer review.

## 9. Risk Management

Risks are evaluated using probability and impact.

Probability:

- Low = 1

- Medium = 2

- High = 3

Impact:

- Low = 1

- Medium = 2

- High = 3

Risk score = Probability x Impact

Risk classification:

- 1-2: Low

- 3-4: Medium

- 6-9: High

The ratings are planning assessments rather than measured statistical probabilities.

## 10. Project Risk Register

| ID | Risk | Probability | Impact | Score | Mitigation | Status |
|---|---|---:|---:|---:|---|---|
| R01 | Unauthorized grade modification | 2 | 3 | 6 | Role checks, validation and audit history | Mitigated in tested cases |
| R02 | Invalid database records | 2 | 3 | 6 | Database constraints and application validation | Mitigated in tested cases |
| R03 | Unauthorized account access | 2 | 3 | 6 | Password hashing and session protection | Partially mitigated |
| R04 | Database loss | 2 | 3 | 6 | Regular backups and restoration testing | Further action required |
| R05 | GPT API credit limitations | 3 | 2 | 6 | Document blocker and retain simulated tests | Open |
| R06 | GPT API timeout or network failure | 2 | 2 | 4 | Error handling and explicit offline mode | Mitigated in simulated tests |
| R07 | Incorrect AI-generated content | 2 | 3 | 6 | Teacher review and output evaluation | Live evaluation pending |
| R08 | Poor application performance | 2 | 2 | 4 | JMeter testing and response monitoring | Mitigated for tested workload |
| R09 | Git merge conflicts | 2 | 2 | 4 | Feature branches and reviewed pull requests | Managed |
| R10 | Docker configuration failure | 2 | 2 | 4 | Docker verification and CI checks | Mitigated in tested environment |
| R11 | Incomplete project documentation | 2 | 2 | 4 | Documentation checklist and peer review | In progress |
| R12 | Exposure of sensitive student data | 2 | 3 | 6 | Restricted access and minimized exports | Partially mitigated |
| R13 | Public demonstration passwords | 3 | 3 | 9 | Restrict application to local classroom use | Open for production |
| R14 | Concurrent grade overwriting | 2 | 2 | 4 | Future revision and concurrency controls | Open |
| R15 | Missed submission deadline | 2 | 3 | 6 | Prioritized backlog and delivery checklist | Managed |

## 11. Defect Management

All identified defects should follow this lifecycle:

1. Identify the defect.

2. Record the defect.

3. Assign severity and priority.

4. Investigate the cause.

5. Implement a correction.

6. Execute the relevant tests again.

7. Perform regression testing.

8. Review and close the defect.

Defect severity levels:

| Severity | Description |
|---|---|
| Critical | Security breach, data loss or complete application failure. |
| High | Major required functionality does not work. |
| Medium | A feature works incorrectly but has a workaround. |
| Low | Minor appearance or documentation problem. |

## 12. Defect and Blocker Register

| ID | Description | Classification | Action | Status |
|---|---|---|---|---|
| D01 | Long feedback was difficult to read in a single-line input. | Usability defect | Replaced input with a resizable text area. | Resolved |
| D02 | Sign-in form token required correction. | Security-related defect | Updated token generation after sign-in. | Resolved |
| D03 | Selenium checked the previous page before navigation completed. | Test automation defect | Added appropriate navigation waiting. | Resolved |
| B01 | GitHub command-line connection failed. | Environment blocker | Used GitHub web interface for repository publication. | Workaround applied |
| B02 | Docker was initially unavailable in Windows. | Environment blocker | Configured WSL2 and installed Docker Desktop. | Resolved |
| B03 | Live GPT API request could not be verified. | External service blocker | Documented unavailable API credits and retained simulated tests. | Open |

Resolved software defects are documented in the verification and validation report.

Environment blockers are distinguished from application defects.

## 13. Continuous Quality Assurance

GitHub Actions provides automated quality verification.

The pipeline includes:

- Dependency installation.

- Python automated tests.

- Selenium browser testing.

- Docker build and health checks.

- JMeter performance testing.

- Test artifact collection.

Automated verification reduces the risk of introducing regressions during project changes.

The project uses continuous integration and delivery verification. Public production deployment is not claimed.

## 14. Quality Gates

### Gate 1 - Requirements

- Functional requirements are identified.

- User stories are documented.

- Acceptance criteria are defined.

### Gate 2 - Implementation

- Required functionality is implemented.

- Database integrity is maintained.

- Relevant security controls are included.

### Gate 3 - Verification

- Automated tests pass.

- Relevant manual checks are completed.

- Security tests pass.

- Performance targets are satisfied.

### Gate 4 - Review

- Changes are documented.

- A pull request is created.

- A collaborator reviews the changes.

- CI checks pass before merging.

### Gate 5 - Classroom Release

- Application starts successfully.

- Docker verification succeeds.

- Required reports are available.

- Known limitations are documented.

- Final report and demonstration are prepared.

The quality gates are proposed project policies. GitHub branch protection enforcement is not claimed.

## 15. Monitoring and Logging

The application records operational information, including:

- Requested endpoints.

- HTTP response status codes.

- Request processing times.

- Student activity.

- Grade modification history.

Monitoring objectives:

- Detect application failures.

- Identify unauthorized requests.

- Observe response times.

- Support troubleshooting.

- Maintain traceability of grade changes.

Application logs and activity records support local monitoring.

Continuous external monitoring, centralized alerting and independently protected audit storage are outside the current implementation.

## 16. Security Quality Assurance

The security approach includes:

- Password hashing.

- Authentication.

- Role-based authorization.

- Student ownership checks.

- Session protection.

- Form token validation.

- Parameterized SQL queries.

- Database constraints.

- Grade validation.

- Grade modification history.

- Restricted data exports.

- Explicit confirmation before GPT data transfer.

Security test evidence is available in the Security Report and automated testing files.

The application is intended for classroom demonstration using fictional records. Public deployment requires additional security controls.

## 17. Requirements Traceability Matrix

| Requirement | Implementation | Verification | Status |
|---|---|---|---|
| Relational database | SQLite and ERD | Database and integration tests | Verified |
| SQL reports | Reporting queries | Automated and manual checks | Verified |
| Big Data export | CSV and JSON export | Integration and manual checks | Verified |
| Quiz generator | Teaching tools | System and simulated API tests | Implemented |
| Feedback summarizer | Teaching tools | System and simulated API tests | Implemented |
| GPT API | API integration | Simulated API tests | Live verification pending |
| Agile methodology | Scrum plan and backlog | Documentation review | Documented |
| Git collaboration | Feature branches and pull requests | GitHub review history | Verified |
| CI/CD | GitHub Actions | Successful workflow execution | Verified |
| Infrastructure as Code | Dockerfile and Compose | Docker verification | Verified |
| Automated testing | Python and Selenium | Test results | Verified |
| Performance testing | JMeter | Load test results | Verified |
| Authentication | Login and sessions | Security and manual tests | Verified |
| Grade protection | Authorization and validation | Security tests | Verified |
| Monitoring | Logs and activity history | Local observation | Evidence review pending |
| Final report | Project documentation | Final review | Pending |
| Final demonstration | Working application | Presentation and demo | Pending |

## 18. Supporting Evidence

Relevant project files:

- docs/EduTrack\_ERD.pdf

- docs/Test\_Report.md

- docs/Security\_Report.md

- docs/Prompt\_Log.md

- docs/Team\_and\_CI.md

- docs/Agile\_Scrum\_Plan.md

- evidence/test-results.txt

- evidence/selenium.txt

- evidence/load-summary.txt

- evidence/load.jtl

- evidence/python314/

- tests/

- Dockerfile

- compose.yaml

- .github/workflows/ci.yml

GitHub repository:

https://github.com/yousseff-88/software

Additional Windows evidence should be retained with the final submission.

## 19. Remaining Quality Limitations

- Successful live GPT API responses have not been verified.

- Live AI output quality evaluation remains pending.

- Large-scale production performance has not been tested.

- Concurrent grade updates require additional protection.

- Demo accounts are not suitable for public production use.

- Database backup and restoration require further verification.

- Formal instructor acceptance remains pending.

- External monitoring and alerting are not implemented.

## 20. Final Quality Assessment

The available verification results demonstrate that EduTrack satisfies its core functional requirements within the tested classroom environment.

The project includes automated testing, manual verification, database integrity controls, security testing, performance testing, Docker configuration and collaborative GitHub workflows.

The Software Quality Assurance plan establishes measurable quality targets, review procedures, risk management and defect tracking.

Remaining limitations are documented transparently. Successful live GPT evaluation and production-level security are not claimed.

The application is suitable for continued classroom verification and preparation for the final project demonstration.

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

### Updated quality assessment

All planned local regression, browser and performance acceptance
criteria were met.

The intermittent ChromeDriver synchronization error is recorded as
a test reliability limitation. Three subsequent runs passed.

Release approval remains conditional on hosted CI and independent
verification of the packaged release.
