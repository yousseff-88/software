# Prompt engineering and evaluation

**20 December 2026** • Demonstration subject DB101 • Full instructions, data and example outputs in `examples/offline-prompts.json`.

## Design

The prompt assigns a beginner teaching role, restricts the task to source material and treats the supplied glossary or notes as data. Two task-specific instructions define JSON shapes. Zero-shot instructions specify the task, while the example JSON illustrates formatting. The response parser validates the expected structure. The teacher remains responsible for checking accuracy. The app never writes a draft into a grade.

| Task | First idea | Implemented improvement |
|---|---|---|
| Quiz | Make a quiz about keys. | Supply four definitions. Request exactly three distinct questions, four distinct choices each and one zero-based answer index. Reject a malformed result. |
| Summary | Tell me about the class. | Use only the supplied comments. Ask for recurring evidence and one next action in at most 60 words. Omit names and marks. |

The first ideas are design comparisons, not earlier API runs. The live backend calls POST /v1/responses with store set to false. Only the glossary or written notes are sent as input. Free text can still contain personal details. Do not send identifiable information.

## Actual offline outputs and evaluation

The local generator uses Python rules, not prompts. The JSON log places planned GPT instructions next to local examples so the same inputs can be reused. The mocked API test checks transport and parsing. No live GPT output was observed.

- **Quiz.** The three answer keys were Primary key, Foreign key and JOIN. All three matched the supplied definitions. Every question had four distinct choices. The exercise checks recognition. It is predictable because the local key follows A, B, C. A teacher could add a scenario asking which field should connect two tables.
- **Summary.** The local rule found that 3 of 5 notes began with “Good explanation of Primary key” and suggested “Practice using Foreign key in a new example.” The count and next step are supported by the source. Counting exact phrases can miss paraphrases and the minority request to revisit both keys.

## Score a real run

Use `python gpt_demo.py --log` with an approved key and review the two outputs in `out/live-prompts.json`. This costs two API requests. Use the same inputs each time for comparison. Give one point per check. Reject a wrong key, invented claim or identifying detail regardless of score.

| Check | Local quiz | Local summary | Live evidence to enter |
|---|---|---|---|
| Format and length match | 1 | 1 | Count items or words. |
| Correct and supported by sources | 1 | 1 | Cite the matching term or note. |
| No identifiers or grades | 1 | 1 | Inspect every field. |
| Added teaching value | 0, simple recall only | 1, actionable example | Record a useful application or action. |
| Overall | 3/4 | 4/4 | Pending real responses. |

Log the model, date, reviewer, scores, observed error and revised prompt in the report before claiming live evaluation. Optional fine-tuning was omitted because the lesson material is small.

## Technical references

- [OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart)
- [Model reference](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
- [Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Flask web security](https://flask.palletsprojects.com/en/stable/web-security/)
- [SQLite 3.39 release notes](https://www.sqlite.org/releaselog/3_39_0.html)
- [Python isolated environments](https://docs.python.org/3.14/library/venv.html)
- [Python bundled pip installer](https://docs.python.org/3.14/library/ensurepip.html)
- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Apache JMeter startup guide](https://jmeter.apache.org/usermanual/get-started.html)
