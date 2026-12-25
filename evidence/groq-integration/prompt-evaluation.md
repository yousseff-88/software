# EduTrack — Prompt Engineering Evaluation

## 1. Evaluation Environment

- Date: December 25, 2026
- Project: EduTrack Learning Management Mini-LMS
- Development branch: feature/groq-ai-integration
- AI provider: Groq
- Configured model: openai/gpt-oss-120b
- Dataset: Fictional educational records
- Automatic fallback: Disabled
- Evaluation method: Manual rubric-based assessment

## 2. Evaluation Objectives

- Evaluate live AI quiz generation.
- Evaluate live AI feedback summarization.
- Identify weaknesses in the original prompts.
- Apply prompt engineering techniques.
- Compare baseline and refined outputs.
- Preserve existing system functionality.

## 3. Prompt Engineering Techniques

1. Role prompting.
2. Few-shot prompting.
3. Constraint-based prompting.
4. Source-grounded prompting.
5. Structured JSON output.
6. Self-verification instructions.
7. Iterative prompt refinement.

## 4. Baseline Weaknesses

### Quiz Generation

Some questions requested glossary terms while providing definitions as answer choices. This reduced question-answer consistency and educational usefulness.

### Feedback Summarization

The baseline summary used singular student references and introduced an unsupported statement about submitted written examples.

## 5. Refinement Results

The refined quiz generated three valid questions with four distinct glossary terms per question. All three answer keys were correct.

The refined feedback summary identified recurring learning needs and recommended a relevant classroom activity without introducing unsupported submission claims.

A minor ambiguity remains in distinguishing repeated practice recommendations from a separate review recommendation.

## 6. Comparative Scores

| Criterion | Baseline Quiz | Refined Quiz | Baseline Summary | Refined Summary |
|---|---:|---:|---:|---:|
| Factual accuracy | 20 | 20 | 15 | 20 |
| Relevance | 20 | 20 | 20 | 20 |
| Correctness | 10 | 20 | 15 | 18 |
| Formatting | 20 | 20 | 20 | 20 |
| Educational usefulness | 10 | 20 | 20 | 20 |
| Total | 80 | 100 | 90 | 98 |

## 7. Overall Improvement

- Baseline average: 85%.
- Refined average: 99%.
- Absolute improvement: 14 percentage points.
- Relative improvement: 16.47%.
- Proposed target: 95%.
- Target achieved: Yes.

## 8. Regression Testing

All 31 automated tests passed following prompt refinement.

The original database reports, offline generation, security controls and existing OpenAI integration passed the applicable automated regression tests.

## 9. Supporting Evidence

- groq-baseline-prompts.json
- groq-refined-prompts.json
- automated-tests.txt
- refined-automated-tests.txt
- docker-status.txt
- docker-logs.txt
- health-check.txt

## 10. Limitations

The evaluation covers one fictional dataset and two generated tasks per prompt version. The scores are manually assigned and do not establish general model accuracy.

Structural validation does not guarantee factual correctness. Teacher review remains necessary.

GPT-OSS is an OpenAI-developed open-weight model accessed through Groq rather than the official OpenAI-hosted API. Instructor acceptance of this alternative remains unconfirmed.

No model fine-tuning was performed.

## 11. Conclusion

Iterative prompt engineering improved the educational quality, source grounding and question-answer consistency of the evaluated AI outputs while preserving the existing EduTrack functionality.
