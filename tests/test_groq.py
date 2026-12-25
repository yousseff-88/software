
"""Automated tests for EduTrack's Groq AI integration."""

import json
import os
import unittest

from io import BytesIO
from unittest.mock import patch

import assistant

from lessons import LESSONS


class GroqIntegrationTests(unittest.TestCase):

    def setUp(self):

        self.content = LESSONS["DB101"][2]

        self.notes = [
            "Good explanation of Primary key. "
            "Practice using Foreign key in a new example.",

            "Good explanation of Primary key. "
            "Practice using Foreign key in a new example."
        ]

        self.quiz = assistant.generate(
            "quiz",
            self.content
        )

        self.summary = assistant.generate(
            "summary",
            self.notes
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

        return BytesIO(
            json.dumps(payload).encode("utf-8")
        )

    @patch.dict(
        os.environ,
        {
            "GROQ_API_KEY": "test-key-not-real",
            "GROQ_MODEL": "openai/gpt-oss-120b"
        }
    )
    @patch("assistant.urlopen")
    def test_groq_quiz_generation(self, mock_urlopen):

        mock_urlopen.return_value = (
            self.mock_response(self.quiz)
        )

        result = assistant.generate(
            "quiz",
            self.content,
            live=True,
            provider="groq"
        )

        self.assertEqual(result, self.quiz)

        self.assertEqual(
            len(result["questions"]),
            3
        )

        mock_urlopen.assert_called_once()

    @patch.dict(
        os.environ,
        {"GROQ_API_KEY": "test-key-not-real"}
    )
    @patch("assistant.urlopen")
    def test_groq_summary_generation(self, mock_urlopen):

        mock_urlopen.return_value = (
            self.mock_response(self.summary)
        )

        result = assistant.generate(
            "summary",
            self.notes,
            live=True,
            provider="groq"
        )

        self.assertEqual(result, self.summary)

        self.assertIn("observation", result)
        self.assertIn("next_step", result)

        mock_urlopen.assert_called_once()

    @patch.dict(
        os.environ,
        {
            "GROQ_API_KEY": "test-key-not-real",
            "GROQ_MODEL": "openai/gpt-oss-120b"
        }
    )
    @patch("assistant.urlopen")
    def test_correct_endpoint_and_model(self, mock_urlopen):

        mock_urlopen.return_value = (
            self.mock_response(self.quiz)
        )

        assistant.generate(
            "quiz",
            self.content,
            live=True,
            provider="groq"
        )

        request = mock_urlopen.call_args.args[0]

        self.assertEqual(
            request.full_url,
            "https://api.groq.com/openai/v1/chat/completions"
        )

        payload = json.loads(
            request.data.decode("utf-8")
        )

        self.assertEqual(
            payload["model"],
            "openai/gpt-oss-120b"
        )

        self.assertEqual(
            payload["response_format"]["type"],
            "json_object"
        )

        self.assertEqual(
            payload["messages"][0]["role"],
            "system"
        )

        self.assertEqual(
            payload["messages"][0]["content"],
            assistant.PROMPTS["quiz"]
        )

    @patch.dict(
        os.environ,
        {"GROQ_API_KEY": ""}
    )
    @patch("assistant.urlopen")
    def test_missing_groq_key(self, mock_urlopen):

        with self.assertRaises(ValueError):

            assistant.generate(
                "quiz",
                self.content,
                live=True,
                provider="groq"
            )

        mock_urlopen.assert_not_called()

    @patch.dict(
        os.environ,
        {"GROQ_API_KEY": "test-key-not-real"}
    )
    @patch("assistant.urlopen")
    def test_network_timeout_no_fallback(self, mock_urlopen):

        mock_urlopen.side_effect = TimeoutError(
            "Simulated timeout"
        )

        with self.assertRaises(TimeoutError):

            assistant.generate(
                "quiz",
                self.content,
                live=True,
                provider="groq"
            )

        mock_urlopen.assert_called_once()

    @patch.dict(
        os.environ,
        {"GROQ_API_KEY": "test-key-not-real"}
    )
    @patch("assistant.urlopen")
    def test_invalid_json_rejected(self, mock_urlopen):

        payload = {
            "choices": [
                {
                    "finish_reason": "stop",
                    "message": {
                        "content": "Invalid JSON response"
                    }
                }
            ]
        }

        mock_urlopen.return_value = BytesIO(
            json.dumps(payload).encode("utf-8")
        )

        with self.assertRaises(ValueError):

            assistant.generate(
                "quiz",
                self.content,
                live=True,
                provider="groq"
            )

    @patch.dict(
        os.environ,
        {"GROQ_API_KEY": "test-key-not-real"}
    )
    @patch("assistant.urlopen")
    def test_invalid_quiz_structure(self, mock_urlopen):

        mock_urlopen.return_value = (
            self.mock_response({"questions": []})
        )

        with self.assertRaises(ValueError):

            assistant.generate(
                "quiz",
                self.content,
                live=True,
                provider="groq"
            )

    @patch.dict(
        os.environ,
        {"GROQ_API_KEY": "test-key-not-real"}
    )
    @patch("assistant.urlopen")
    def test_empty_choices_rejected(self, mock_urlopen):

        mock_urlopen.return_value = BytesIO(
            json.dumps(
                {"choices": []}
            ).encode("utf-8")
        )

        with self.assertRaises(ValueError):

            assistant.generate(
                "quiz",
                self.content,
                live=True,
                provider="groq"
            )

    @patch("assistant.urlopen")
    def test_offline_mode_no_external_request(
        self,
        mock_urlopen
    ):

        result = assistant.generate(
            "quiz",
            self.content,
            live=False,
            provider="groq"
        )

        self.assertEqual(result, self.quiz)

        mock_urlopen.assert_not_called()

    @patch("assistant.urlopen")
    def test_unsupported_provider(self, mock_urlopen):

        with self.assertRaises(ValueError):

            assistant.generate(
                "quiz",
                self.content,
                live=True,
                provider="unknown"
            )

        mock_urlopen.assert_not_called()


if __name__ == "__main__":
    unittest.main()
