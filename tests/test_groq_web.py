
"""Web integration and security tests for Groq AI Studio."""

import io
import json
import os

from unittest.mock import patch

import assistant
from lessons import LESSONS
from test_project import Fixture


class GroqWebTests(Fixture):

    def setUp(self):
        super().setUp()

        environment = patch.dict(
            os.environ,
            {
                "GROQ_API_KEY": "test-key-not-real",
                "GROQ_MODEL": "openai/gpt-oss-120b",
                "OPENAI_API_KEY": ""
            }
        )

        environment.start()
        self.addCleanup(environment.stop)

        network = patch("assistant.urlopen")
        self.send = network.start()
        self.addCleanup(network.stop)

        self.send.side_effect = AssertionError(
            "Unexpected external API request"
        )

    def mock_response(self, result):
        payload = {
            "model": "openai/gpt-oss-120b",
            "choices": [
                {
                    "finish_reason": "stop",
                    "message": {
                        "content": json.dumps(result)
                    }
                }
            ]
        }

        self.send.side_effect = None
        self.send.return_value = io.BytesIO(
            json.dumps(payload).encode("utf-8")
        )

    def request_draft(self, kind="quiz", **extra):
        fields = {
            "course": "1",
            "kind": kind,
            "mode": "groq",
            "consent": "yes"
        }

        fields.update(extra)

        return self.post("/studio", **fields)

    def test_anonymous_studio_access(self):
        response = self.web.get("/studio")

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, "/login")
        self.send.assert_not_called()

    def test_student_groq_access_denied(self):
        self.login("maya")

        self.assertEqual(
            self.web.get("/studio").status_code,
            403
        )

        response = self.request_draft()

        self.assertEqual(response.status_code, 403)
        self.send.assert_not_called()

    def test_groq_missing_csrf(self):
        self.login()

        response = self.web.post(
            "/studio",
            data={
                "course": "1",
                "kind": "quiz",
                "mode": "groq",
                "consent": "yes"
            }
        )

        self.assertEqual(response.status_code, 400)
        self.send.assert_not_called()

    def test_groq_consent_required(self):
        self.login()

        response = self.request_draft(consent="")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Confirm", response.data)
        self.assertNotIn(b"Show answer", response.data)
        self.send.assert_not_called()

    def test_groq_missing_key(self):
        self.login()

        with patch.dict(os.environ, {"GROQ_API_KEY": ""}):
            response = self.request_draft()

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"Show answer", response.data)
        self.assertNotIn(b"Teacher review", response.data)
        self.send.assert_not_called()

    def test_teacher_groq_quiz(self):
        self.login()

        glossary = LESSONS["DB101"][2]

        draft = assistant.generate(
            "quiz",
            glossary,
            live=False
        )

        self.mock_response(draft)

        response = self.request_draft()

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Groq GPT-OSS", response.data)
        self.assertIn(b"Teacher review", response.data)
        self.assertIn(b"Show answer", response.data)

        self.send.assert_called_once()

        request = self.send.call_args.args[0]

        self.assertEqual(
            request.full_url,
            "https://api.groq.com/openai/v1/chat/completions"
        )

        payload = json.loads(request.data)

        self.assertEqual(
            payload["model"],
            "openai/gpt-oss-120b"
        )

        self.assertEqual(
            payload["messages"][0]["content"],
            assistant.PROMPTS["quiz"]
        )

        self.assertEqual(
            json.loads(payload["messages"][1]["content"]),
            glossary
        )

        self.assertNotIn(
            b"test-key-not-real",
            response.data
        )

    def test_teacher_groq_summary(self):
        self.login()

        draft = {
            "observation": "Primary key understanding is strong.",
            "next_step": "Practise using a foreign key."
        }

        self.mock_response(draft)

        response = self.request_draft(kind="summary")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Teacher review", response.data)
        self.assertIn(
            b"Primary key understanding is strong.",
            response.data
        )
        self.assertIn(
            b"Practise using a foreign key.",
            response.data
        )

        self.send.assert_called_once()

        payload = json.loads(
            self.send.call_args.args[0].data
        )

        notes = json.loads(
            payload["messages"][1]["content"]
        )

        self.assertIsInstance(notes, list)
        self.assertEqual(len(notes), 5)

        self.assertEqual(
            payload["messages"][0]["content"],
            assistant.PROMPTS["summary"]
        )

        self.assertNotIn("Maya", json.dumps(notes))
        self.assertNotIn("Omar", json.dumps(notes))
        self.assertNotIn(
            b"test-key-not-real",
            response.data
        )

    def test_groq_timeout_no_fallback(self):
        self.login()

        self.send.side_effect = TimeoutError(
            "Simulated network timeout"
        )

        with patch("assistant.local_quiz") as fallback:
            response = self.request_draft()

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"No usable GPT draft", response.data)
        self.assertNotIn(b"Show answer", response.data)

        self.send.assert_called_once()
        fallback.assert_not_called()

    def test_groq_invalid_response(self):
        self.login()

        self.mock_response({"questions": []})

        with patch("assistant.local_quiz") as fallback:
            response = self.request_draft()

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"No usable GPT draft", response.data)
        self.assertNotIn(b"Show answer", response.data)

        self.send.assert_called_once()
        fallback.assert_not_called()

    def test_offline_studio_no_external_request(self):
        self.login()

        response = self.request_draft(
            mode="offline",
            consent=""
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Show answer", response.data)
        self.send.assert_not_called()
