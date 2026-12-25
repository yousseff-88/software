# EduTrack Learning Management Mini-LMS

## Monitoring, Logging and Docker Deployment Report

**Project:** EduTrack Learning Management Mini-LMS

**Course:** Software Engineering

**Verification Date:** December 24, 2026

**Environment:** Windows 11 and Docker Desktop

**Report Version:** 1.0

**Status:** Local Monitoring Successfully Verified

---

## Current status — 25 December 2026 (v1.1.0 development)

This update supersedes earlier status statements in the historical v1.0 documentation below. The original OpenAI-hosted API attempt was unsuccessful; the optional Groq integration now successfully generates live quiz and feedback drafts using the configured `openai/gpt-oss-120b` model. This is an OpenAI-developed open-weight model hosted by Groq, not the official OpenAI-hosted API. Instructor acceptance remains unconfirmed. Offline rules and the original OpenAI provider remain available. No silent fallback is used.

The development branch is `feature/groq-ai-integration`. The original v1.0.0 release remains intact. The new branch has not yet been approved, merged or released. Final academic report and presentation are not started.

### Isolated AI development environment

On 25 December 2026, Docker Engine 29.10.2 and Compose 5.8.1 were verified. The separate project `edutrack-ai-dev` ran `edutrack-ai-dev-web-1` on host loopback port 5052 mapped to container port 5000, with its own classroom volume. Compose validation and build succeeded; the container was healthy and `/health` returned HTTP 200 with `{"database":"ready","status":"ok"}`. Both external keys were unset for this container; offline quiz and summary worked. The local live Groq launcher used port 5051 separately. Evidence: `../evidence/groq-integration/docker-status.txt`, `health-check.txt` and `docker-logs.txt`.

The initial integration checks predate prompt refinement. Rebuild and final CI verification remain pending. Health checks are not live AI latency measurements or a load test. No public deployment, centralized monitoring or alerting is claimed.

---

## Historical documentation — original assessment (20–24 December 2026)

The following original sections are retained for traceability. Their status tables, instructions and conclusions describe the earlier version; where they differ, the current update above takes precedence.


## 1. Executive Summary

EduTrack implements application monitoring, request logging,

database health verification and container-based deployment.

The monitoring system helps developers identify application

failures, authentication problems, database availability issues

and potential performance problems.

The application was successfully deployed using Docker Compose

on a Windows 11 environment. The container reported a healthy

status, the database was ready, and all three manually executed

HTTP endpoint checks returned their expected responses.

Application logs successfully recorded request timestamps,

HTTP methods, endpoint names, response status codes and

server-side processing times.

All results documented in this report are based on actual

execution and observed terminal output.

---

## 2. Monitoring Objectives

The main objectives of the monitoring system are:

1. Verify that the application is running correctly.

2. Monitor application availability.

3. Verify database readiness.

4. Record incoming HTTP requests.

5. Record HTTP response status codes.

6. Measure request processing times.

7. Identify application errors.

8. Verify authentication enforcement.

9. Support debugging and troubleshooting.

10. Provide evidence for software quality assurance.

11. Support reproducible Docker deployment.

12. Improve system maintainability.

---

## 3. Technology Stack

| Component | Technology |
|---|---|
| Operating System | Windows 11 |
| Container Platform | Docker Desktop |
| Container Management | Docker Compose |
| Programming Language | Python 3.14 |
| Web Framework | Flask |
| Application Server | Waitress |
| Database | SQLite |
| Monitoring | Application health endpoint |
| Logging | Python application logging |
| HTTP Verification | cURL |
| Version Control | Git and GitHub |
| Continuous Integration | GitHub Actions |

---

## 4. Monitoring Architecture

The monitoring architecture consists of the following components:

    User / Browser / cURL

             |

             v

    localhost:5000

             |

             v

    Docker Container

             |

             v

    Waitress Application Server

             |

             v

    Flask Application

         |         |

         v         v

    SQLite DB    Application Logger

         |         |

         v         v

    Health Check  Docker Compose Logs

The application receives HTTP requests through the Waitress

server. Flask processes the requests and communicates with

the SQLite database when necessary.

The health endpoint provides application and database readiness

information. Application logging records request information

that can be retrieved through Docker Compose.

---

## 5. Docker Deployment

EduTrack uses Docker to provide a reproducible application

environment.

### 5.1 Infrastructure Configuration

The following files define the container infrastructure:

- Dockerfile

- compose.yaml

- .dockerignore

- requirements.txt

These files support Infrastructure as Code by describing the

application environment and deployment configuration.

### 5.2 Deployment Command

    docker compose up -d --build

This command builds the Docker image and starts the application

container in detached mode.

### 5.3 Container Verification Command

    docker compose ps

### 5.4 Actual Deployment Results

| Property | Actual Result |
|---|---|
| Container Name | manual\_source-web-1 |
| Service Name | web |
| Application Command | python app.py |
| Container Status | Running |
| Health Status | Healthy |
| Host Address | 127.0.0.1 |
| Host Port | 5000 |
| Container Port | 5000 |
| Docker Image Build | Successful |
| Network Creation | Successful |
| Database Volume Creation | Successful |

The final container status was:

    Up 20 seconds (healthy)

The application was accessible through:

    http://127.0.0.1:5000

This deployment was performed locally and was not a public

production deployment.

---

## 6. Application Health Monitoring

### 6.1 Health Endpoint

EduTrack provides the following health endpoint:

    GET /health

The endpoint reports application status and database readiness.

### 6.2 Verification Command

    curl -i http://127.0.0.1:5000/health

### 6.3 Actual Response

    HTTP/1.1 200 OK

    Content-Type: application/json

    Server: waitress

    {"database":"ready","status":"ok"}

### 6.4 Result Interpretation

The HTTP 200 response confirms that the health endpoint

responded successfully.

The database readiness response confirms that the application

reported its database as ready during the verification.

| Health Indicator | Result |
|---|---|
| Application Availability | Passed |
| Database Readiness | Passed |
| HTTP Response | 200 OK |
| JSON Response | Valid |
| Container Health | Healthy |

Overall health verification result: PASSED.

---

## 7. HTTP Endpoint Verification

Three manual HTTP checks were executed using cURL.

### 7.1 Test MON-01: Application Health

Request:

    GET /health

Expected result:

    HTTP 200 OK

Actual result:

    HTTP 200 OK

Test status: PASSED.

### 7.2 Test MON-02: Homepage Authentication

Command:

    curl -I http://127.0.0.1:5000/

Expected result:

An unauthenticated user should be redirected to the login page.

Actual result:

    HTTP/1.1 302 FOUND

    Location: /login

Test status: PASSED.

### 7.3 Test MON-03: Protected Reports Endpoint

Command:

    curl -i http://127.0.0.1:5000/reports

Expected result:

An unauthenticated user should not be allowed to access

the protected reporting functionality.

Actual result:

    HTTP/1.1 302 FOUND

    Location: /login

Test status: PASSED.

### 7.4 HTTP Verification Summary

| Test ID | Endpoint | Expected | Actual | Status |
|---|---|---|---|---|
| MON-01 | /health | 200 | 200 | PASS |
| MON-02 | / | 302 | 302 | PASS |
| MON-03 | /reports | 302 | 302 | PASS |

Total manual HTTP tests: 3

Passed: 3

Failed: 0

Pass rate: 100%

These checks verify the selected endpoints only and do not

represent complete application security or availability testing.

---

## 8. Application Logging System

EduTrack records application request information using

Python application logging.

### 8.1 Recorded Information

The observed application logs contain:

- Request timestamp.

- Logging severity level.

- HTTP request method.

- Application endpoint name.

- HTTP response status code.

- Server-side request processing time.

### 8.2 Log Retrieval Command

    docker compose logs --tail=30 web

### 8.3 Live Log Monitoring

Developers can follow application logs using:

    docker compose logs -f web

Press Ctrl+C to exit the log viewer.

Exiting the log viewer does not stop the Docker container.

### 8.4 Actual Application Logs

    [2026-12-24 18:36:20,881] INFO in app:

    GET endpoint=health status=200 time_ms=1.0

    [2026-12-24 18:36:41,445] INFO in app:

    GET endpoint=health status=200 time_ms=0.7

    [2026-12-24 18:37:01,111] INFO in app:

    GET endpoint=health status=200 time_ms=3.3

    [2026-12-24 18:37:01,988] INFO in app:

    GET endpoint=health status=200 time_ms=1.2

    [2026-12-24 18:37:22,611] INFO in app:

    GET endpoint=health status=200 time_ms=1.4

    [2026-12-24 18:37:23,724] INFO in app:

    HEAD endpoint=home status=302 time_ms=1.5

    [2026-12-24 18:37:29,125] INFO in app:

    GET endpoint=report status=302 time_ms=1.3

The entries above reproduce the observed log information,

with line breaks added for readability.

---

## 9. Performance Monitoring

Application logs provide server-side request processing times

in milliseconds.

### 9.1 Actual Recorded Measurements

| Request | Endpoint | HTTP Status | Time (ms) |
|---|---|---|---:|
| 1 | health | 200 | 1.0 |
| 2 | health | 200 | 0.7 |
| 3 | health | 200 | 3.3 |
| 4 | health | 200 | 1.2 |
| 5 | health | 200 | 1.4 |
| 6 | home | 302 | 1.5 |
| 7 | report | 302 | 1.3 |

### 9.2 Performance Summary

| Metric | Result |
|---|---:|
| Recorded Requests | 7 |
| Total Processing Time | 10.4 ms |
| Minimum Processing Time | 0.7 ms |
| Average Processing Time | 1.49 ms |
| Median Processing Time | 1.3 ms |
| Maximum Processing Time | 3.3 ms |
| HTTP 200 Responses | 5 |
| HTTP 302 Responses | 2 |
| HTTP 500 Responses | 0 |

### 9.3 Interpretation

The recorded requests were processed successfully with low

server-side processing times in the local Docker environment.

No HTTP 500 responses were observed in this seven-request sample.

These measurements are not equivalent to complete browser

loading times or network response times.

The sample is limited and must not be used to claim production

performance or scalability.

Separate performance testing was conducted using Apache JMeter.

The corresponding results are documented in Test\_Report.md

and the performance evidence files.

---

## 10. Security Monitoring and Verification

The HTTP responses confirmed the presence of several security

headers and authentication controls.

### 10.1 Content Security Policy

Observed header:

    Content-Security-Policy: default-src 'self';

    object-src 'none'; base-uri 'none';

    frame-ancestors 'none'; form-action 'self'

Purpose:

Restricts permitted content sources and reduces exposure

to certain content injection attacks.

### 10.2 Clickjacking Protection

Observed header:

    X-Frame-Options: DENY

Purpose:

Prevents the application from being embedded in frames

by other websites.

### 10.3 MIME-Type Protection

Observed header:

    X-Content-Type-Options: nosniff

Purpose:

Instructs browsers not to perform MIME-type sniffing.

### 10.4 Cache Control

Observed header:

    Cache-Control: no-store

Purpose:

Instructs clients and caches not to store the response.

### 10.5 Authentication Enforcement

Unauthenticated requests to the homepage and reports endpoint

returned HTTP 302 redirects to the login page.

This confirms that authentication was enforced for the

selected protected routes during the verification.

### 10.6 Security Verification Summary

| Security Control | Observed Result |
|---|---|
| Content Security Policy | Present |
| Clickjacking Protection | Present |
| MIME-Type Protection | Present |
| Cache Control | Present |
| Homepage Authentication | Enforced |
| Reports Authentication | Enforced |

These observations do not constitute a comprehensive

penetration test or security certification.

Additional security testing is documented in Security\_Report.md.

---

## 11. Troubleshooting and Incident Management

### 11.1 Incident Identification

Incident ID: INC-001

Incident title: Docker container port conflict.

The initial Docker image build completed successfully.

However, the container failed to start because host TCP

port 5000 was already occupied.

### 11.2 Actual Error

    Error response from daemon:

    ports are not available

    listen tcp4 127.0.0.1:5000:

    bind: Only one usage of each socket address

    is normally permitted.

### 11.3 Impact

The Docker container could not start.

The application image had already been built successfully.

The issue prevented container startup rather than image creation.

### 11.4 Root Cause Investigation

The following command was executed:

    netstat -ano | findstr :5000

Actual result:

    TCP 127.0.0.1:5000 LISTENING 13336

The process was identified using:

    tasklist /FI "PID eq 13336"

Actual result:

    python.exe

Further process inspection confirmed that the Python process

was running the EduTrack launch.py script.

The root cause was a previously running local EduTrack server

occupying the same port required by the Docker container.

### 11.5 Resolution

Normal process termination was attempted:

    taskkill /PID 13336

Windows reported that forced termination was required.

After identifying the process as EduTrack, the following

command was executed:

    taskkill /F /PID 13336

Actual result:

    SUCCESS: The process with PID 13336

    has been terminated.

The port was checked again and the TCP listening entry

was no longer present.

The Docker container was restarted using:

    docker compose up -d --build

### 11.6 Recovery Verification

The container subsequently reported:

    Up 20 seconds (healthy)

The health endpoint returned HTTP 200 OK and reported

the database as ready.

### 11.7 Incident Summary

| Property | Result |
|---|---|
| Incident ID | INC-001 |
| Category | Deployment |
| Root Cause | Host port conflict |
| Affected Port | 5000 |
| Conflicting Process | EduTrack Python launcher |
| Resolution | Stop conflicting process |
| Source Code Changes | None required |
| Configuration Changes | None required |
| Recovery Verification | Successful |
| Final Status | Resolved |

### 11.8 Preventive Actions

- Check port availability before starting Docker.

- Avoid running the local server and Docker deployment

  simultaneously on the same host port.

- Prefer graceful application shutdown.

- Verify process identity before terminating a process.

- Avoid forced termination during database write operations.

- Verify container health after restarting.

- Document deployment errors and their resolutions.

---

## 12. Database Monitoring

EduTrack uses SQLite for relational data storage.

The Docker deployment uses a named database volume.

The created volume was:

    manual_source_classroom

The health endpoint reported:

    "database":"ready"

This verifies the observed database readiness response.

The Docker database is separate from the database used by

the desktop Python deployment.

Database persistence across container recreation was not

specifically tested as part of this monitoring exercise.

The health endpoint does not replace database integrity,

backup, recovery or security testing.

---

## 13. Monitoring and CI/CD Integration

EduTrack uses GitHub Actions for continuous integration.

The project workflow includes automated checks covering

application testing, browser testing, Docker verification

and performance testing.

The local monitoring verification complements the hosted

CI workflow by demonstrating that the application can also

be deployed and monitored on a Windows development machine.

Relevant project activities include:

- GitHub repository management.

- Feature branch development.

- Pull request creation.

- Collaborator review and approval.

- Automated workflow execution.

- Docker image building.

- Container health verification.

- Application log inspection.

- Test evidence collection.

The monitoring exercise verifies local deployment.

It does not establish continuous production deployment.

---

## 14. Monitoring Evidence Files

The following files were generated on December 24, 2026.

| Evidence File | Size | Description |
|---|---:|---|
| evidence/docker-status.txt | 361 bytes | Container status |
| evidence/health-check.txt | 853 bytes | Health response |
| evidence/authentication-check.txt | 1047 bytes | Authentication redirect |
| evidence/monitoring-logs.txt | 1163 bytes | Application logs |

Total size of the four monitoring evidence files:

    3424 bytes

The files were created using actual terminal commands.

Their existence and sizes were confirmed using:

    dir evidence

The saved logs may contain additional health checks recorded

after the seven-request sample analyzed in this report.

---

## 15. Evidence Reproduction Commands

### Start the application

    docker compose up -d --build

### Check container status

    docker compose ps

### Check application and database health

    curl -i http://127.0.0.1:5000/health

### Verify homepage authentication

    curl -I http://127.0.0.1:5000/

### Verify reports authentication

    curl -i http://127.0.0.1:5000/reports

### View recent application logs

    docker compose logs --tail=30 web

### Save container status

    docker compose ps > evidence\docker-status.txt

### Save health response

    curl -i http://127.0.0.1:5000/health > evidence\health-check.txt 2>&1

### Save authentication response

    curl -i http://127.0.0.1:5000/reports > evidence\authentication-check.txt 2>&1

### Save application logs

    docker compose logs --tail=50 web > evidence\monitoring-logs.txt 2>&1

### Stop the deployment when finished

    docker compose down

Do not use the -v option unless permanent deletion of

the Docker database volume is intended.

---

## 16. Monitoring Quality Indicators

The following indicators can be used to evaluate EduTrack.

| Indicator | Target | Observed Result |
|---|---|---|
| Container Health | Healthy | Healthy |
| Health Endpoint | HTTP 200 | HTTP 200 |
| Database Readiness | Ready | Ready |
| Protected Route | Login Redirect | HTTP 302 |
| Request Logging | Available | Available |
| Processing Time Logging | Available | Available |
| HTTP Verification | 3/3 Pass | 3/3 Pass |
| HTTP 500 in Sample | 0 | 0 |
| Deployment Recovery | Successful | Successful |

All selected monitoring verification targets were achieved.

These are classroom verification indicators rather than

production service-level agreements.

---

## 17. Logging Privacy and Security

Monitoring information should be handled responsibly.

The observed request logs contain endpoint names, timestamps,

HTTP methods, response codes and processing times.

Passwords, API keys and student grade values were not present

in the displayed seven-request sample.

The following practices are recommended:

- Never publish API keys.

- Never record user passwords in application logs.

- Avoid logging authentication tokens.

- Avoid logging unnecessary student information.

- Review evidence before uploading it to GitHub.

- Restrict access to sensitive logs.

- Define log retention and deletion policies.

- Use fictional classroom data for public demonstrations.

The observed sample does not prove that every possible

application operation is free from sensitive logging.

---

## 18. Current Limitations

The following limitations remain:

1. Monitoring was verified in a local Docker environment.

2. No public production deployment was performed.

3. No external monitoring dashboard was implemented.

4. No automated incident alerting was implemented.

5. No centralized log aggregation was implemented.

6. No long-term availability measurements were collected.

7. The monitoring performance sample contains seven requests.

8. Database backup and disaster recovery were not tested here.

9. CPU and memory utilization were not measured in this exercise.

10. Production scalability has not been established.

11. Live GPT API functionality remains unverified because

    usable API credits were unavailable during verification.

The live GPT limitation is independent of the successful

Docker health and application logging verification.

---

## 19. Future Improvements

Potential future improvements include:

### 19.1 Centralized Monitoring

Integrate Prometheus and Grafana to provide dashboards

for application health and performance.

### 19.2 Automated Alerting

Configure alerts for:

- Application downtime.

- Database failures.

- Repeated HTTP 500 responses.

- Excessive response times.

- Container health failures.

### 19.3 Centralized Logging

Introduce centralized log collection using a suitable

logging platform.

### 19.4 Resource Monitoring

Monitor CPU usage, memory usage, disk utilization and

container resource consumption.

### 19.5 Database Reliability

Introduce scheduled backups, recovery testing and

database integrity monitoring.

### 19.6 Production Readiness

Introduce HTTPS, secure credential management, stronger

deployment controls and appropriate access restrictions

before any public deployment.

These improvements are proposed future work and are not

claimed as implemented project features.

---

## 20. Requirements Traceability

| Course Requirement | Implementation | Evidence | Status |
|---|---|---|---|
| Infrastructure as Code | Dockerfile and Compose | Project files | Verified |
| Container Deployment | Docker Desktop | docker-status.txt | Verified |
| Application Monitoring | Health endpoint | health-check.txt | Verified |
| Database Readiness | Health response | health-check.txt | Verified |
| Application Logging | Python logging | monitoring-logs.txt | Verified |
| Performance Monitoring | Request processing times | monitoring-logs.txt | Verified |
| Authentication | Protected routes | authentication-check.txt | Verified |
| Incident Management | Port conflict investigation | Section 11 | Verified |
| Continuous Integration | GitHub Actions | Workflow results | Verified |
| External Monitoring | Proposed future work | Section 19 | Not implemented |
| Automated Alerts | Proposed future work | Section 19 | Not implemented |

---

## 21. Related Project Documentation

The monitoring report should be reviewed together with:

- README.md

- docs/EduTrack\_ERD.pdf

- docs/Test\_Report.md

- docs/Security\_Report.md

- docs/Prompt\_Log.md

- docs/Team\_and\_CI.md

- docs/Agile\_Scrum\_Plan.md

- docs/SQA\_Plan.md

- Dockerfile

- compose.yaml

- .github/workflows/ci.yml

- evidence/test-results.txt

- evidence/selenium.txt

- evidence/load-summary.txt

- evidence/load.jtl

These documents provide supporting information about

the application architecture, testing, software quality,

security, development methodology and CI/CD workflow.

---

## 22. AI Usage Declaration

Generative AI assistance was used to help organize this

report, explain monitoring concepts, interpret terminal

output and prepare the documentation structure.

The deployment commands and verification commands were

executed by the project developer on the Windows machine.

The reported HTTP responses, container status, processing

times and evidence file sizes were obtained from actual

terminal output supplied by the developer.

AI-generated documentation should be reviewed by the

project team before final submission.

---

## 23. Final Conclusion

EduTrack successfully demonstrated local container-based

deployment, application health monitoring, database readiness

reporting, HTTP request logging and authentication enforcement.

A real deployment incident involving port 5000 was identified,

investigated and resolved without requiring source code or

configuration changes.

The application subsequently reported a healthy container

status and returned the expected HTTP responses.

All three manual HTTP verification checks passed.

Application logs successfully recorded timestamps, request

methods, endpoint names, response status codes and processing

times.

Four monitoring evidence files were successfully generated

and saved inside the project evidence directory.

The monitoring and logging implementation satisfies the

demonstrated local classroom verification objectives.

Production monitoring, external dashboards, automated

alerting and long-term availability monitoring remain

potential future improvements.

---

**Final Verification Status: PASSED**

**Deployment Status: Healthy**

**Monitoring Status: Successfully Verified**

**Logging Status: Successfully Verified**

**Evidence Status: Saved Locally**

**GitHub Publication Status: Pending**

**End of Report**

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

### Updated runtime monitoring

The isolated Docker development instance was verified on
127.0.0.1:5052. Its health endpoint reported a ready database
and an operational application.

Final Docker evidence is stored in:

- `evidence/groq-integration/final-docker-status.txt`
- `evidence/groq-integration/final-health-check.txt`
- `evidence/groq-integration/final-authentication-check.txt`
- `evidence/groq-integration/final-docker-logs.txt`

These checks demonstrate local runtime health, not continuous
production monitoring or a service availability guarantee.
