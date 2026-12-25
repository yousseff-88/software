# EduTrack Learning Management Mini-LMS
## Generative AI Integration, Prompt Engineering and Evaluation Report

**Course:** Software Engineering
**Project:** EduTrack Learning Management Mini-LMS
**Original Assessment:** December 20, 2026
**Updated Assessment:** December 24, 2026
**Version:** 2.0
**Status:** Groq live evaluation completed; final branch verification pending

---

## Current status — 25 December 2026 (v1.1.0 development)

This update supersedes earlier status statements in the historical v1.0 documentation below. The original OpenAI-hosted API attempt was unsuccessful; the optional Groq integration now successfully generates live quiz and feedback drafts using the configured `openai/gpt-oss-120b` model. This is an OpenAI-developed open-weight model hosted by Groq, not the official OpenAI-hosted API. Instructor acceptance remains unconfirmed. Offline rules and the original OpenAI provider remain available. No silent fallback is used.

The development branch is `feature/groq-ai-integration`. The original v1.0.0 release remains intact. The new branch has not yet been approved, merged or released. Final academic report and presentation are not started.

### Live prompt engineering experiment

On 25 December 2026, the Groq connection returned HTTP 200. Live quiz and summary generation succeeded in the teacher interface and in two logged comparison runs. Each comparison used the same fictional DB101 glossary and five feedback notes. The baseline and refined logs preserve the exact instructions, inputs, outputs, configured model and timestamps.

| Criterion (20 points each) | Baseline quiz | Refined quiz | Baseline summary | Refined summary |
|---|---:|---:|---:|---:|
| Factual accuracy | 20 | 20 | 15 | 20 |
| Relevance | 20 | 20 | 20 | 20 |
| Correctness | 10 | 20 | 15 | 18 |
| Formatting | 20 | 20 | 20 | 20 |
| Educational usefulness | 10 | 20 | 20 | 20 |
| Total | 80 | 100 | 90 | 98 |

The manually assigned average increased from 85% to 99% (14 percentage points). This is a small paired example comparison, not a general accuracy estimate or independent assessment. The earlier offline four-point rubric is historical and not directly comparable.

The baseline quiz asked for terms while offering definitions in two questions. The refined prompt requires glossary terms as choices, distinct questions and correct zero-based indices. The refined summary prompt requires class-level observations, accurate counts, source grounding, no invented submissions and one actionable next step within 60 words. It includes an illustrative counting example, not a fine-tuning dataset. The refined summary still slightly conflates repeated practice with a separate review recommendation. Teacher review remains pending in the logs.

Techniques: role assignment, explicit constraints, source grounding, illustrative examples, JSON formatting and self-check instructions. No model fine-tuning was performed. Structural validation is not factual validation. No formal latency or token-usage benchmark was performed.

Evidence: `../evidence/groq-integration/groq-baseline-prompts.json`, `groq-refined-prompts.json`, `prompt-evaluation.md`, and `refined-automated-tests.txt` in the same evidence directory. Reproduce using `python groq_demo.py --log` with a private key and explicit consent; archive prior output first. The provider uses the Groq chat completions endpoint, JSON-object response format and environment variables `GROQ_API_KEY` and `GROQ_MODEL`. The original OpenAI Responses API remains separate.

---

## Historical documentation — original assessment (20–24 December 2026)

The following original sections are retained for traceability. Their status tables, instructions and conclusions describe the earlier version; where they differ, the current update above takes precedence.


## 1. Executive Summary

EduTrack integrates Generative AI functionality to support
teachers in preparing educational materials and reviewing
student feedback.

The application provides two main teaching tools:

1. Automatic quiz generation.
2. Student feedback summarization.

The project implements an OpenAI GPT API integration,
task-specific prompts, structured JSON responses,
output validation and explicit data transfer confirmation.

An independent offline generation mode is also available.

The offline mode uses Python rules rather than a
Generative AI model.

Automated tests successfully verified selected API
integration behavior using a simulated provider.

A real API execution was attempted, but successful
live GPT output could not be obtained.

The account had no available API credits during
verification.

Therefore, this report distinguishes implemented
functionality, offline evaluation, simulated API testing
and pending live model evaluation.

---

## 2. Project Objectives

The Generative AI component aims to:

- Reduce teacher preparation time.
- Generate educational quiz drafts.
- Summarize recurring student feedback.
- Identify useful teaching actions.
- Demonstrate GPT API integration.
- Apply prompt engineering techniques.
- Generate structured responses.
- Validate AI-generated content.
- Protect student information.
- Maintain teacher supervision.
- Evaluate output accuracy and usefulness.
- Document AI usage transparently.

The generated materials are intended as teacher-reviewed
drafts rather than automatically approved academic content.

---

## 3. AI Functional Requirements

| ID | Requirement | Status |
|---|---|---|
| AI-01 | Generate quiz drafts | Implemented |
| AI-02 | Summarize feedback | Implemented |
| AI-03 | Connect to GPT API | Implemented |
| AI-04 | Apply task-specific prompts | Implemented |
| AI-05 | Request structured JSON | Implemented |
| AI-06 | Validate response structure | Implemented |
| AI-07 | Require data transfer confirmation | Verified |
| AI-08 | Support offline generation | Verified |
| AI-09 | Handle API failures | Observed |
| AI-10 | Evaluate live GPT output | Pending |

---

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| AI Provider | OpenAI |
| API Interface | Responses API |
| API Endpoint | POST /v1/responses |
| Response Format | JSON |
| HTTP Communication | Python standard library |
| Offline Generation | Python rules |
| Automated Testing | Python unittest |
| Configuration | Environment variables |

The configured default model is gpt-5.4-mini.

The model can be changed through the OPENAI_MODEL
environment variable.

The configured model was not successfully verified
through a completed live API response.

---

## 5. AI Integration Architecture

The Generative AI workflow is organized as follows:

    Teacher
       |
       v
    Teaching Tools
       |
       v
    Select Course and Task
       |
       v
    Select Generation Mode
       |
       +-------------------------+
       |                         |
       v                         v
    Offline Mode              GPT API Mode
       |                         |
       v                         v
    Python Rules           Transfer Confirmation
       |                         |
       |                         v
       |                   Prompt Construction
       |                         |
       |                         v
       |                   OpenAI Responses API
       |                         |
       +------------+------------+
                    |
                    v
             Output Validation
                    |
                    v
              Teacher Review

The two generation modes are intentionally separate.

An API failure must not silently produce an offline
answer that is presented as a GPT-generated response.

---

## 6. Relevant Source Files

| File | Purpose |
|---|---|
| assistant.py | Prompt definitions and generation logic |
| app.py | Teaching tools and application routes |
| lessons.py | Educational glossary and course material |
| gpt_demo.py | Live API demonstration utility |
| CHECK_GPT.bat | Windows GPT verification launcher |
| tests/test_project.py | Automated integration and security tests |
| examples/offline-prompts.json | Offline examples and planned prompts |
| docs/Prompt_Log.md | Prompt engineering and evaluation report |

---

## 7. Quiz Generation

The quiz generator prepares educational questions
based on supplied course glossary definitions.

The demonstration course is DB101: Database Systems.

### Quiz requirements

The generated quiz should contain:

- Exactly three distinct questions.
- Four distinct answer choices per question.
- One correct answer per question.
- A zero-based correct answer index.
- Questions supported by the supplied definitions.
- Structured JSON output.
- No unnecessary personal information.

The teacher reviews the generated questions before
using them in an educational assessment.

---

## 8. Feedback Summarization

The feedback summarizer analyzes supplied written
feedback comments.

Its objectives are to:

- Identify recurring feedback patterns.
- Summarize supported observations.
- Recommend one useful teaching action.
- Avoid unsupported conclusions.
- Exclude names and academic marks.
- Produce a concise response.

The requested maximum summary length is 60 words.

The generated summary supports teacher decision-making.

It does not automatically modify student grades,
academic records or assessment decisions.

---

## 9. Prompt Engineering Strategy

EduTrack applies several prompt engineering techniques.

### 9.1 Role Assignment

The prompt assigns a beginner-level teaching role.

Purpose:

Encourage educationally appropriate language and
responses suitable for introductory course material.

### 9.2 Task-Specific Instructions

Separate instructions are used for quiz generation
and feedback summarization.

Purpose:

Reduce ambiguity and clearly define the expected task.

### 9.3 Source Grounding

The model is instructed to use only the supplied
glossary definitions or feedback comments.

Purpose:

Reduce unsupported claims and unrelated content.

### 9.4 Zero-Shot Task Instructions

The task is described directly through instructions
and output requirements.

The model is not supplied with a collection of
completed task demonstrations.

### 9.5 Output Format Example

An example JSON structure illustrates the expected
response format.

This is a formatting example rather than a full
few-shot educational training dataset.

### 9.6 Constraint-Based Prompting

The prompt specifies constraints such as:

- Number of questions.
- Number of choices.
- Correct answer index.
- Maximum summary length.
- Exclusion of personal information.
- Use of supplied source material.

### 9.7 Structured Output

The model is instructed to return JSON.

The application validates the response structure
before presenting the draft.

This report does not claim that a provider-enforced
JSON Schema feature was used unless confirmed in
the actual implementation.

### 9.8 Data and Instruction Separation

Supplied glossary definitions and feedback notes
are treated as task data.

This helps distinguish educational source material
from the instructions defining the task.

It does not guarantee complete protection against
all prompt injection techniques.

---

## 10. Prompt Improvement Comparison

| Task | Initial Design Idea | Implemented Improvement |
|---|---|---|
| Quiz | Make a quiz about keys. | Supply four definitions and require three distinct questions, four distinct choices and a zero-based answer index. |
| Summary | Tell me about the class. | Use only supplied comments, identify recurring evidence and provide one action in at most 60 words. |

The initial ideas are conceptual design comparisons.

They are not earlier live API experiments.

No comparative live model performance improvement
is claimed.

---

## 11. Illustrative Quiz Prompt

The following example summarizes the implemented
prompt requirements for documentation purposes.

It is not a verbatim API request transcript.

    Act as a beginner-level educational assistant.

    Use only the supplied course glossary.

    Generate exactly three distinct multiple-choice
    questions.

    Each question must contain four distinct choices.

    Provide one zero-based correct answer index
    for each question.

    Return the result using the requested JSON format.

    Do not introduce unsupported information.

The actual implemented instructions are available
in assistant.py and examples/offline-prompts.json.

---

## 12. Illustrative Feedback Prompt

The following example summarizes the implemented
feedback prompt requirements.

It is not a verbatim API request transcript.

    Act as an educational feedback assistant.

    Use only the supplied feedback comments.

    Identify recurring observations supported
    by the comments.

    Recommend one useful teaching action.

    Keep the summary within 60 words.

    Do not include names or academic marks.

    Return the requested JSON structure.

The actual implemented instructions are available
in the project source and example files.

---

## 13. GPT API Integration

The live backend uses the OpenAI Responses API.

API operation:

    POST /v1/responses

The implementation sets:

    store = false

The request contains task instructions and the
relevant glossary or written feedback notes.

API credentials must be supplied privately.

The API key must never be:

- Hard-coded in the application.
- Uploaded to GitHub.
- Included in screenshots.
- Included in documentation.
- Shared through public messages.
- Recorded in application logs.

Setting store to false is an API configuration
choice. It should not be interpreted as a guarantee
that no provider-side data retention applies.

---

## 14. Output Validation

The response parser validates the expected output
structure.

Validation helps prevent malformed responses from
being presented as acceptable educational drafts.

The quiz format includes:

- Question content.
- Answer choices.
- Correct answer index.

The summary format follows its task-specific
expected structure.

Structural validation does not guarantee factual
accuracy, teaching quality or absence of bias.

Teacher review remains necessary.

---

## 15. Offline Generation Mode

EduTrack includes an offline generation option.

The offline generator uses deterministic Python rules.

It does not require:

- An OpenAI API key.
- An external model.
- API credits.
- An internet connection for generation.

The offline mode supports educational demonstration
when external API access is unavailable.

Offline results must be identified as rule-based
outputs rather than GPT-generated outputs.

---

## 16. Actual Offline Quiz Evaluation

The original offline quiz demonstration used
DB101 educational glossary material.

The three correct answer terms were:

1. Primary key.
2. Foreign key.
3. JOIN.

All three answer keys matched the supplied
definitions.

Every question contained four distinct choices.

### Strengths

- Correct answer keys.
- Valid question structure.
- Source-supported content.
- Suitable introductory recognition practice.

### Limitations

The correct answer positions followed A, B and C.

This predictable pattern reduces assessment quality.

The questions mainly tested recognition rather
than advanced application.

### Recommended improvement

Include scenario-based questions requiring students
to apply database concepts.

For example, ask which field should connect
two related database tables.

This improvement is proposed rather than claimed
as a newly evaluated implementation.

---

## 17. Actual Offline Feedback Evaluation

The original offline summary evaluated five
feedback notes.

The local rule identified that three of the five
notes began with:

    Good explanation of Primary key

The generated next action was:

    Practice using Foreign key in a new example.

### Strengths

- The recurring pattern was supported by the notes.
- The recommended action was relevant.
- The result was concise.
- The example did not include identifying details.

### Limitations

Exact phrase matching can miss paraphrased comments.

The rule may underrepresent less frequent feedback.

The minority request to revisit both keys was
not fully represented.

These limitations illustrate why a contextual
language model may offer additional teaching value.

That potential improvement has not yet been
verified through live GPT output.

---

## 18. Actual Offline Evaluation Scores

The original evaluation used four criteria.

Each satisfied criterion received one point.

| Evaluation Criterion | Offline Quiz | Offline Summary |
|---|---:|---:|
| Format and length | 1 | 1 |
| Correctness and source support | 1 | 1 |
| No identifiers or grades | 1 | 1 |
| Added teaching value | 0 | 1 |
| Total | 3/4 | 4/4 |
| Percentage | 75% | 100% |

These scores are based on the original documented
offline examples.

They are not GPT model evaluation scores.

The quiz lost one point because it mainly
tested simple recognition.

The summary received the teaching value point
because it suggested an actionable example.

---

## 19. Simulated GPT API Testing

The automated integration test uses a simulated
external provider response.

The simulated test verifies selected integration
behavior, including transport and response parsing.

This allows the application integration to be
tested without requiring paid API requests.

### Advantages

- Repeatable testing.
- Controlled test responses.
- No external API cost.
- Reduced network dependency.
- Suitable for automated CI execution.

### Limitations

Simulated responses cannot establish:

- Real provider availability.
- Actual model output quality.
- Live API compatibility in every situation.
- Real model latency.
- Real token consumption.
- Real API cost.
- Live model accuracy.

Mocked API testing is valid integration evidence,
but it is not a replacement for live model evaluation.

---

## 20. Live GPT API Verification Attempt

A live GPT API execution was attempted during
Windows project verification.

The application did not produce a successful
GPT-generated draft.

The observed application message was:

    Draft failed. Check your model, key, credits
    or network. No fallback used.

The OpenAI API account showed an available
credit balance of $0.00.

### Verification status

| Item | Observed Result |
|---|---|
| GPT Integration | Implemented |
| Live Execution Attempt | Performed |
| Successful Live Output | Not obtained |
| Available API Credits | $0.00 |
| Application Error Handling | Observed |
| Silent Offline Fallback | Not used, according to the displayed message |
| Live Model Evaluation | Pending |

The unavailable API credit balance is a known
blocker.

The displayed application message does not
independently establish the precise provider
error or exclude other possible causes.

No successful live response is claimed.

---

## 21. API Credit Limitation and Project Decision

The project retains its original OpenAI integration.

The current development decision is to postpone
live API verification until usable credits become
available or the instructor confirms an acceptable
alternative assessment method.

No alternative AI provider was introduced.

No fabricated API responses were recorded.

The remaining software engineering activities
continued independently of the live GPT limitation.

The implementation, offline generation and
simulated tests remain available for demonstration.

Instructor acceptance of simulated testing in place
of live execution has not been confirmed.

---

## 22. AI Data Privacy

External AI requests require careful data handling.

The application requires explicit confirmation
before an external GPT data transfer.

The source material should contain only information
appropriate for the educational task.

The project uses fictional classroom data.

### Privacy requirements

- Remove student names.
- Remove unnecessary identifiers.
- Avoid including academic marks.
- Avoid sending confidential information.
- Review feedback comments before transfer.
- Obtain appropriate institutional approval.
- Keep API credentials private.
- Use teacher-reviewed educational material.

Free-text comments can still contain identifying
or sensitive information.

Prompt instructions alone cannot guarantee
complete privacy protection.

---

## 23. AI Security Testing

The automated security suite verifies that
unconfirmed GPT requests do not initiate
an external network call.

Expected result:

    Zero external network calls.

Observed simulated result:

    Zero network function calls.

Test status: PASSED.

This verifies the tested confirmation control.

It does not establish comprehensive AI security
or protection against every prompt injection
or data leakage scenario.

Additional security controls and limitations are
documented in Security_Report.md.

---

## 24. Human Oversight

EduTrack uses AI as a teaching assistance tool.

The teacher remains responsible for:

- Checking factual accuracy.
- Reviewing answer keys.
- Evaluating question difficulty.
- Correcting unsupported claims.
- Checking summary completeness.
- Reviewing privacy concerns.
- Approving educational materials.

AI-generated drafts are not automatically written
into academic grades.

Human review is required before educational use.

---

## 25. Live GPT Evaluation Rubric

The same four-point rubric should be used when
live GPT output becomes available.

| Criterion | Score | Evaluation Method |
|---|---:|---|
| Format and length | 0 or 1 | Count questions, choices or words |
| Accuracy and source support | 0 or 1 | Compare against glossary or comments |
| Privacy | 0 or 1 | Inspect every output field |
| Teaching value | 0 or 1 | Evaluate usefulness and application |
| Total | 0 to 4 | Add all criterion scores |

A response should be rejected regardless of its
total score if it contains:

- An incorrect answer key.
- An invented factual claim.
- Identifying personal information.

The same source inputs should be reused when
comparing offline and live outputs.

---

## 26. Comparative Evaluation

| Evaluation Area | Offline Quiz | Offline Summary | Live GPT |
|---|---|---|---|
| Output available | Yes | Yes | Pending |
| Format and length | 1/1 | 1/1 | Not evaluated |
| Source accuracy | 1/1 | 1/1 | Not evaluated |
| Privacy | 1/1 | 1/1 | Not evaluated |
| Teaching value | 0/1 | 1/1 | Not evaluated |
| Total | 3/4 | 4/4 | Not evaluated |
| Percentage | 75% | 100% | Not available |

No live GPT score has been assigned.

The offline scores must not be used as evidence
of actual GPT model performance.

---

## 27. Future Live Evaluation Procedure

When an approved API key with usable credits
becomes available, the following procedure
can be performed.

1. Review the educational source material.
2. Remove identifying information.
3. Stop the running application if necessary.
4. Open the project directory.
5. Activate the Python virtual environment.
6. Run the GPT demonstration utility.
7. Enter the API key privately.
8. Confirm the external data transfer.
9. Generate a quiz.
10. Generate a feedback summary.
11. Inspect the generated responses.
12. Apply the evaluation rubric.
13. Record the actual model and date.
14. Document errors and improvements.
15. Update the final project report.

Windows environment activation:

    .venv\Scripts\activate.bat

Live demonstration:

    python gpt_demo.py

Live evaluation log:

    python gpt_demo.py --log

The logging operation is intended to make two
API requests and may incur charges.

Expected evaluation file after successful execution:

    out/live-prompts.json

The API key must not be included in the output
submitted to the instructor or published to GitHub.

---

## 28. Live Evaluation Record Template

Complete this record only after obtaining actual
live model responses.

| Property | Actual Result |
|---|---|
| Evaluation Date | Pending |
| Model | Pending |
| Reviewer | Pending |
| Quiz Output | Pending |
| Summary Output | Pending |
| Quiz Score | Pending |
| Summary Score | Pending |
| Observed Errors | Pending |
| Response Time | Pending |
| Token Usage | Pending |
| Prompt Improvements | Pending |

No estimated or invented results should be
entered as actual measurements.

---

## 29. Fine-Tuning and Alternative Techniques

Fine-tuning was not implemented.

The project uses a small amount of educational
source material that can be supplied directly
through task-specific prompts.

The current implementation focuses on:

- Prompt engineering.
- Source grounding.
- Output constraints.
- Response validation.
- Human review.

Potential future improvements include:

- Few-shot educational examples.
- More advanced scenario-based questions.
- Improved feedback theme identification.
- Retrieval-based educational grounding.
- Automated factual consistency checks.
- Comparative model evaluation.

These techniques are proposed future improvements,
not completed project features.

---

## 30. Requirements Traceability

| Requirement | Implementation or Evidence | Status |
|---|---|---|
| Generative AI Integration | OpenAI Responses API code | Implemented |
| Quiz Generator | Teaching tools | Implemented |
| Feedback Summarizer | Teaching tools | Implemented |
| Prompt Engineering | Task-specific instructions | Implemented |
| Structured Output | JSON response requirements | Implemented |
| Output Validation | Response parser | Implemented |
| Offline Demonstration | Python rules | Verified |
| API Integration Testing | Simulated provider | Passed |
| AI Transfer Confirmation | Security test | Passed |
| Prompt Evaluation | Offline rubric | Completed |
| Live GPT Attempt | Windows verification | Attempted |
| Live GPT Output | External provider response | Pending |
| Live Output Evaluation | Four-point rubric | Pending |
| Fine-Tuning | Optional future technique | Not implemented |

---

## 31. AI Evidence Files

| Evidence | Location |
|---|---|
| Prompt definitions | assistant.py |
| Educational source material | lessons.py |
| Offline examples | examples/offline-prompts.json |
| Integration tests | tests/test_project.py |
| Automated test results | evidence/test-results.txt |
| Live demonstration utility | gpt_demo.py |
| Windows verification launcher | CHECK_GPT.bat |
| Security assessment | docs/Security_Report.md |
| Testing documentation | docs/Test_Report.md |
| AI documentation | docs/Prompt_Log.md |

A successful live-prompts.json file has not
been verified.

It must not be listed as completed live evidence
until it contains genuine successful API responses.

---

## 32. Current Limitations

1. Successful live GPT execution remains unverified.

2. The API account had no available credits
   during the verification attempt.

3. Offline generation uses Python rules rather
   than a language model.

4. Simulated provider responses cannot establish
   real model output quality.

5. Offline quiz questions mainly assess recognition.

6. Offline feedback analysis can miss paraphrases.

7. Comprehensive prompt injection testing has
   not been performed.

8. Real model response times and token usage
   have not been measured.

9. Fine-tuning has not been implemented.

10. Instructor acceptance of the current live
    API limitation remains unconfirmed.

---

## 33. Technical References

The following references are retained from the
original project documentation.

- OpenAI API quickstart:
  https://developers.openai.com/api/docs/quickstart

- Configured model reference:
  https://developers.openai.com/api/docs/models/gpt-5.4-mini

- Structured model outputs:
  https://developers.openai.com/api/docs/guides/structured-outputs

- Flask web security:
  https://flask.palletsprojects.com/en/stable/web-security/

- SQLite release notes:
  https://www.sqlite.org/releaselog/3_39_0.html

- Python virtual environments:
  https://docs.python.org/3.14/library/venv.html

- Python pip installer:
  https://docs.python.org/3.14/library/ensurepip.html

- Docker Desktop for Windows:
  https://docs.docker.com/desktop/setup/install/windows-install/

- Apache JMeter startup guide:
  https://jmeter.apache.org/usermanual/get-started.html

These references support further technical review.

The model reference and external documentation
should be checked again before live deployment.

---

## 34. AI Usage Declaration

Generative AI assistance was used during the
EduTrack project to support software development,
technical explanations, troubleshooting, test
interpretation and documentation preparation.

AI assistance helped organize:

- Application architecture.
- Development workflows.
- Testing documentation.
- Security documentation.
- Scrum planning.
- Quality assurance documentation.
- Monitoring documentation.
- Prompt engineering explanations.
- Technical report preparation.

The project developer performed the actual Windows
verification commands and GitHub activities.

The project team is responsible for reviewing,
understanding, testing and presenting the software.

AI-generated explanations and documentation
must be checked against the actual implementation.

Offline outputs, simulated API results and live
GPT outputs must be identified separately.

No successful live GPT response or model evaluation
score has been fabricated.

---

## 35. Final Conclusion

EduTrack implements a Generative AI integration
designed to support quiz generation and student
feedback summarization.

The application demonstrates task-specific prompt
engineering, structured output requirements,
response validation, privacy confirmation and
teacher supervision.

The original offline quiz evaluation achieved
3 out of 4 points.

The original offline summary evaluation achieved
4 out of 4 points.

Simulated API integration and security testing
provided additional implementation evidence.

A live API execution was attempted but did not
produce a successful GPT-generated draft.

Live verification remains pending because usable
API credits were unavailable.

The project retains the original OpenAI integration
and does not claim successful live model execution.

---

**GPT API Integration: Implemented**

**Quiz Generator: Implemented**

**Feedback Summarizer: Implemented**

**Prompt Engineering: Implemented**

**Offline Quiz Evaluation: 3/4**

**Offline Summary Evaluation: 4/4**

**Simulated API Testing: Passed**

**Data Transfer Confirmation: Verified**

**Live GPT Execution: Attempted but Unsuccessful**

**Live Model Evaluation: Pending**

**AI Usage Declaration: Documented**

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

### Final AI regression verification

The refined prompts remain unchanged.

Manual prompt evaluation results:

| Task | Baseline | Refined |
|---|---:|---:|
| Quiz generation | 80/100 | 100/100 |
| Feedback summarization | 90/100 | 98/100 |
| Average | 85/100 | 99/100 |

The average manual rubric score increased by 14 percentage points.
This is a small fictional-data evaluation, not a statistically
validated model accuracy measurement.

The final automated suite passed all 41 tests, including mocked
Groq backend and web integration checks.

No additional live API requests were required for these final tests.
