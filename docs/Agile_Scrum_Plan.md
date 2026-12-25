# EduTrack Learning Management Mini-LMS

## Agile and Scrum Project Management Plan

**Course:** CCAS.4.3 Software Engineering

**Project:** Project 4 - EduTrack

**Theme:** Online Learning and Student Performance

**Methodology:** Agile Scrum

**Documentation date:** 24 December 2026


## Current status — 25 December 2026 (v1.1.0 development)

This update supersedes earlier status statements in the historical v1.0 documentation below. The original OpenAI-hosted API attempt was unsuccessful; the optional Groq integration now successfully generates live quiz and feedback drafts using the configured `openai/gpt-oss-120b` model. This is an OpenAI-developed open-weight model hosted by Groq, not the official OpenAI-hosted API. Instructor acceptance remains unconfirmed. Offline rules and the original OpenAI provider remain available. No silent fallback is used.

The development branch is `feature/groq-ai-integration`. The original v1.0.0 release remains intact. The new branch has not yet been approved, merged or released. Final academic report and presentation are not started.

### Additional AI enhancement cycle

| Backlog item | Status |
|---|---|
| Verify Groq connection and isolate development | Completed |
| Integrate optional provider and preserve offline/OpenAI | Completed |
| Generate live quiz and summary | Completed |
| Compare and refine prompts | Completed |
| Synchronize technical documentation | In progress |
| Dedicated route tests, Docker and CI regression | Pending |
| Peer review, release and technical sign-off | Pending |

This is a record of incremental development and remaining work, not evidence of additional Scrum meetings or measured sprint velocity. Instructor acceptance of the provider is still unconfirmed. Final report and presentation remain pending.

---

## Historical documentation — original assessment (20–24 December 2026)

The following original sections are retained for traceability. Their status tables, instructions and conclusions describe the earlier version; where they differ, the current update above takes precedence.

## 1. Project Vision

EduTrack is a web-based learning management system designed to help teachers manage student grades, course enrollments and feedback while allowing students to access lessons and monitor their academic performance.

The system also supports database reporting, Big Data exports and AI-assisted teaching tools.

## 2. Agile Methodology

Agile Scrum was selected as the project management methodology because it supports:

- Incremental software development.

- Continuous testing and improvement.

- Team collaboration.

- Early identification of problems.

- Flexible requirements management.

- Regular software delivery.

- Continuous feedback.

The following Scrum structure represents the proposed project management plan. Actual completed activities are supported separately by GitHub records and testing evidence.

## 3. Scrum Roles

| Role | Responsibilities |
|---|---|
| Product Owner | Define requirements, prioritize features and review acceptance criteria. |
| Scrum Master | Coordinate activities, identify blockers and facilitate communication. |
| Backend Developer | Develop the database, SQL queries and application logic. |
| Frontend Developer | Develop dashboards, login pages and user interfaces. |
| QA Engineer | Perform functional, security, automated and performance testing. |
| DevOps Engineer | Manage GitHub, CI/CD, Docker and monitoring. |

Team members may perform multiple roles depending on team size.

## 4. Product Backlog

| ID | Feature | Priority | Story Points | Status |
|---|---|---|---:|---|
| PB01 | Relational database and ERD | High | 5 | Implemented |
| PB02 | User authentication | High | 5 | Implemented |
| PB03 | Role-based access control | High | 5 | Implemented |
| PB04 | Teacher dashboard | High | 5 | Implemented |
| PB05 | Student dashboard | High | 5 | Implemented |
| PB06 | Course enrollment | High | 3 | Implemented |
| PB07 | Grade management | High | 5 | Implemented |
| PB08 | Teacher feedback | High | 3 | Implemented |
| PB09 | Lesson completion tracking | High | 3 | Implemented |
| PB10 | SQL analytical reports | High | 5 | Implemented |
| PB11 | CSV and JSON exports | High | 3 | Verified |
| PB12 | Quiz generator | High | 5 | Implemented |
| PB13 | Feedback summarizer | High | 5 | Implemented |
| PB14 | GPT API integration | High | 5 | Live evaluation pending |
| PB15 | Unit and integration testing | High | 5 | Verified |
| PB16 | System and acceptance testing | High | 5 | Verified |
| PB17 | Selenium UI testing | High | 5 | Verified |
| PB18 | JMeter performance testing | High | 5 | Verified |
| PB19 | Security testing | High | 5 | Verified |
| PB20 | Docker containerization | High | 5 | Verified |
| PB21 | GitHub CI/CD pipeline | High | 5 | Verified |
| PB22 | Monitoring and logging | Medium | 3 | Implemented |
| PB23 | Collaborative pull requests | High | 3 | Verified |
| PB24 | Final project report | High | 5 | Pending |
| PB25 | Final presentation and demo | High | 3 | Pending |

Story points are planning estimates, not measured working hours.

## 5. User Stories and Acceptance Criteria

### US01 - Authentication

As a user, I want to sign in securely so that I can access my account.

Acceptance criteria:

- Valid credentials allow access.

- Invalid credentials are rejected.

- Unauthenticated users cannot access protected pages.

- Users can sign out successfully.

### US02 - Student Enrollment

As a teacher, I want to enroll students in courses so that they can access learning materials.

Acceptance criteria:

- Teachers can enroll existing students.

- Duplicate enrollments are rejected.

- Students cannot perform unauthorized enrollment operations.

### US03 - Grade Management

As a teacher, I want to record grades so that students can monitor their performance.

Acceptance criteria:

- Grades must be whole numbers between 0 and 100.

- Valid grades are saved in the database.

- Invalid grades are rejected.

- Grade changes are recorded in the activity history.

- Students cannot modify grades.

### US04 - Student Dashboard

As a student, I want to view my courses, grades and feedback so that I can monitor my academic progress.

Acceptance criteria:

- Students can view their enrolled courses.

- Students can view their own grades.

- Teacher feedback is displayed.

- Unauthorized access to other student records is prevented.

### US05 - Lesson Completion

As a student, I want to mark lessons as completed so that I can track my learning progress.

Acceptance criteria:

- A lesson can be marked as completed.

- The dashboard updates the completion count.

- Repeated completion requests do not create duplicate completion records.

### US06 - Analytical Reports

As a teacher, I want to view analytical reports so that I can evaluate student performance.

Acceptance criteria:

- Reports display calculated database results.

- SQL aggregation and joins are supported.

- Students cannot access teacher reports.

### US07 - Big Data Export

As a teacher, I want to export data so that it can be used in the Big Data course project.

Acceptance criteria:

- CSV and JSON formats are supported.

- Students, courses, enrollments, grades and activity are exported.

- The export contains ten data files.

- Passwords and private feedback comments are excluded.

### US08 - AI Teaching Tools

As a teacher, I want to generate quizzes and summarize feedback so that I can prepare educational materials efficiently.

Acceptance criteria:

- The system supports quiz generation.

- The system supports feedback summarization.

- Offline mode works without an API key.

- GPT API mode requires explicit confirmation.

- API errors are handled without silently replacing GPT output.

- Live GPT output quality must be evaluated when API access is available.

### US09 - Security

As a system user, I want protected information to remain secure so that unauthorized users cannot modify or access it.

Acceptance criteria:

- Passwords are stored as hashes.

- Unauthorized requests are rejected.

- Database constraints prevent invalid records.

- Grade tampering attempts are rejected.

- Role-based permissions are enforced.

## 6. Proposed Sprint Plan

### Sprint 1 - Foundation and Database

Duration: One week.

Objectives:

- Define project requirements.

- Design the ERD.

- Create relational database tables.

- Implement authentication.

- Establish teacher and student roles.

- Develop initial dashboards.

Expected deliverables:

- ERD and relational schema.

- Working database.

- Login system.

- Initial application interface.

### Sprint 2 - Core LMS Features

Duration: One week.

Objectives:

- Implement course enrollment.

- Develop grade management.

- Add teacher feedback.

- Implement lesson completion tracking.

- Develop SQL reports.

- Add CSV and JSON exports.

- Implement AI teaching tools.

Expected deliverables:

- Functional teacher and student dashboards.

- Gradebook.

- Analytical reports.

- Big Data exports.

- Quiz generator and feedback summarizer.

### Sprint 3 - Testing, Security and Delivery

Duration: One week.

Objectives:

- Perform unit and integration testing.

- Perform system and acceptance testing.

- Conduct Selenium browser testing.

- Conduct JMeter performance testing.

- Verify application security.

- Configure Docker and GitHub Actions.

- Review documentation.

- Prepare the final report and demonstration.

Expected deliverables:

- Test report.

- Security report.

- Docker configuration.

- CI/CD pipeline.

- Reviewed GitHub repository.

- Final project documentation.

## 7. Scrum Events

| Event | Purpose | Proposed Frequency |
|---|---|---|
| Sprint Planning | Select tasks and define sprint objectives. | Beginning of each sprint |
| Daily Scrum | Discuss progress, next tasks and blockers. | Daily |
| Sprint Review | Demonstrate completed functionality. | End of each sprint |
| Sprint Retrospective | Identify improvements for future work. | End of each sprint |
| Backlog Refinement | Review priorities and clarify requirements. | Throughout the project |

These are proposed ceremonies. Attendance and completed meetings should only be recorded when they actually occur.

## 8. Definition of Done

A feature is considered complete when:

- Its functional requirements are implemented.

- Its acceptance criteria are satisfied.

- Relevant automated tests pass.

- Security requirements are considered.

- Documentation is updated.

- No credentials are committed.

- Relevant changes are reviewed before merging.

## 9. GitHub Branching Strategy

The project uses feature-based development.

Main branches:

- main: Stable and reviewed project version.

- feature/documentation: Documentation improvements.

- feature/testing-documentation: Verification and testing documentation.

Development workflow:

1. Create a feature branch.

2. Implement or document the required changes.

3. Commit changes with a descriptive message.

4. Open a pull request.

5. Request a collaborator review.

6. Wait for automated CI checks.

7. Resolve any identified problems.

8. Merge approved changes into main.

## 10. Actual Collaboration Evidence

Repository:

https://github.com/yousseff-88/software

Pull Request 1:

https://github.com/yousseff-88/software/pull/1

Pull Request 2:

https://github.com/yousseff-88/software/pull/2

Pull Request 2 documented the Windows verification and testing results.

Observed evidence:

- A separate feature branch was created.

- Documentation changes were committed.

- A pull request was opened.

- A collaborator submitted an approving review.

- Automated CI checks passed.

- No merge conflicts were reported.

- The approved pull request was merged into main.

Merge commit: 685ba61

This provides evidence of branching, review, continuous integration and merging. It does not independently establish that every team member contributed application code.

## 11. Continuous Integration and Delivery

GitHub Actions automates project verification.

The pipeline includes:

- Dependency installation.

- Automated Python testing.

- Selenium UI testing.

- Docker build and health verification.

- JMeter performance testing.

- Test artifact collection.

Docker provides a reproducible application environment.

The project supports continuous delivery of verified software artifacts. Public production deployment is outside the current classroom scope.

## 12. Project Progress

Verified automated testing:

- Unit tests: 5/5.

- Integration tests: 6/6.

- Security tests: 7/7.

- System tests: 2/2.

- Acceptance tests: 1/1.

- Total Python tests: 21/21.

- Selenium checkpoints: 5/5.

- JMeter requests: 110 successful requests.

Additional evidence:

- Working teacher and student interfaces.

- CSV and JSON exports.

- Role-based access restrictions.

- Docker verification.

- Successful GitHub Actions execution.

- Approved and merged collaborative pull request.

## 13. Remaining Work and Blockers

- Complete live GPT API evaluation when API credits are available.

- Complete the formal Software Quality Assurance plan.

- Review monitoring and logging evidence.

- Update outdated project documentation.

- Prepare the final project report.

- Prepare the final presentation and demonstration.

The GPT API integration is implemented, but successful live model output has not yet been verified. Offline functionality and simulated API tests do not replace live evaluation.

## 14. Conclusion

EduTrack uses an Agile Scrum planning approach supported by feature-based development, automated testing, GitHub collaboration and continuous integration.

The available verification evidence demonstrates that the core learning management functionality operates successfully within the tested classroom environment. Remaining limitations must be documented before final submission.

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

### AI enhancement milestone

Groq provider integration, prompt refinement, local regression testing,
web security testing, Docker verification, Selenium testing and JMeter
performance testing have been completed.

Remaining release tasks are hosted CI, collaborative review,
release publication and independent release verification.
