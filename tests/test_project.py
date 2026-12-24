"""Run from the main folder: python -m unittest discover -s tests -v"""

import io
import json
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from app import create_app, parse_mark
from assistant import generate, validate
from database import connect, reports, setup
from lessons import LESSONS


class Unit(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual([parse_mark(x) for x in ("0", "100")], [0, 100])

    def test_bad_marks(self):
        for x in ["-1", "101", "four", "3.5", "", "00 7"]:
            with self.assertRaises(ValueError):
                parse_mark(x)

    def test_quiz_answer_keys(self):
        for _, _, terms in LESSONS.values():
            draft = validate("quiz", generate("quiz", terms))
            for q in draft["questions"]:
                correct = q["options"][q["answer"]]
                self.assertIn(terms[correct], q["question"])

    def test_extract_summary(self):
        result = generate("summary", ["Clear work. Revise loops."] * 2 + ["Try again. Read."])
        self.assertIn("2 of 3", result["observation"])
        self.assertEqual(result["next_step"], "Revise loops.")

    def test_invalid_model_reply(self):
        for kind, bad in [
            ("quiz", {"questions": []}),
            ("summary", {"observation": "", "next_step": "X"}),
        ]:
            with self.assertRaises(ValueError):
                validate(kind, bad)


class Fixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.TemporaryDirectory()
        cls.seed = Path(cls.folder.name) / "seed.sqlite"
        setup(cls.seed)

    @classmethod
    def tearDownClass(cls):
        cls.folder.cleanup()

    def setUp(self):
        path = self.seed.with_name("test.sqlite")
        shutil.copyfile(self.seed, path)
        self.app = create_app(path)
        self.app.testing = True
        self.app.logger.disabled = True
        self.web = self.app.test_client()
        self.db = connect(path)
        self.addCleanup(self.db.close)

    def post(self, path, **fields):
        with self.web.session_transaction() as s:
            fields["csrf"] = s["csrf"]
        return self.web.post(path, data=fields)

    def login(self, name="teacher"):
        self.web.get("/login")
        pw = "Teach123!" if name == "teacher" else "Learn123!"
        self.assertEqual(self.post("/login", username=name, password=pw).status_code, 302)

    def value(self, query):
        return self.db.execute(query).fetchone()[0]


class Integration(Fixture):
    def test_join_and_aggregate(self):
        sections = reports(self.db)
        data = [[tuple(r) for r in rows] for _, rows in sections]
        self.assertIn(("DB101", 6, 5, 404, 80.8), data[1])
        self.assertIn(("DA210", 0, 0, 0, None), data[1])
        self.assertIn(("Hana Omar", 0), data[2])
        self.assertEqual(len(data[0]), 2)
        self.assertIn(("DB101", 4), data[3])

    def test_update_and_audit(self):
        self.login()
        self.assertEqual(
            self.post("/grades/1", score="87", feedback="Improved").status_code, 302
        )
        self.assertEqual(self.value("SELECT score FROM grades WHERE enrollment_id=1"), 87)
        latest = self.db.execute(
            "SELECT actor_id,old_score,new_score FROM activity ORDER BY id DESC"
        ).fetchone()
        self.assertEqual(tuple(latest), (1, 84, 87))

    def test_export_formats(self):
        self.login()
        archive = ZipFile(io.BytesIO(self.web.get("/export").data))
        self.assertEqual(len(archive.namelist()), 10)
        self.assertEqual(len(json.loads(archive.read("grades.json"))), 14)
        self.assertEqual(len(archive.read("grades.csv").splitlines()), 15)
        for name in archive.namelist():
            for private in (b"Maya", b"password", b"feedback", b"Teach123"):
                self.assertNotIn(private, archive.read(name))

    def test_duplicate_enrollment(self):
        self.login()
        self.assertEqual(self.post("/courses/1/enroll", student="2").status_code, 409)
        self.assertEqual(self.value("SELECT COUNT(*) FROM enrollments"), 15)

    @patch.dict("os.environ", {"OPENAI_API_KEY": "dummy-for-testing"})
    @patch("assistant.urlopen")
    def test_two_mocked_gpt_calls(self, send):
        self.login()
        for kind, content in [
            ("quiz", LESSONS["DB101"][2]),
            ("summary", ["Clear. Review keys."]),
        ]:
            sample = json.dumps(generate(kind, content))
            payload = {
                "status": "completed",
                "output": [
                    {"type": "message", "content": [{"type": "output_text", "text": sample}]}
                ],
            }
            send.return_value = io.BytesIO(json.dumps(payload).encode())
            html = self.post("/studio", course="1", kind=kind, mode="live", consent="yes")
            self.assertIn(b"GPT API", html.data)
            self.assertIn(b"Teacher review", html.data)
            sent = json.loads(send.call_args.args[0].data)
            self.assertFalse(sent["store"])
            self.assertNotIn("Maya", sent["input"])
            self.assertIn("JSON", sent["instructions"])
        self.assertEqual(send.call_count, 2)

    @patch.dict("os.environ", {"OPENAI_API_KEY": "dummy-for-testing"})
    @patch("assistant.urlopen", side_effect=TimeoutError)
    def test_gpt_timeout(self, send):
        self.login()
        r = self.post("/studio", course="1", kind="quiz", mode="live", consent="yes")
        self.assertIn(b"No usable GPT draft", r.data)


class Security(Fixture):
    def test_anonymous_denied(self):
        for url in ["/", "/reports", "/studio", "/courses/1", "/export"]:
            self.assertEqual(self.web.get(url).location, "/login")

    def test_bad_login_and_hash(self):
        self.web.get("/login")
        result = self.post("/login", username="teacher", password="wrong")
        self.assertEqual(result.status_code, 401)
        self.assertEqual(self.web.get("/").location, "/login")
        self.assertNotIn("Teach123!", self.value("SELECT password_hash FROM users WHERE id=1"))

    def test_student_grade_unchanged(self):
        self.login("maya")
        n = self.value("SELECT COUNT(*) FROM activity")
        self.assertEqual(self.post("/grades/1", score="100", feedback="").status_code, 403)
        self.assertEqual(self.value("SELECT score FROM grades WHERE enrollment_id=1"), 84)
        self.assertEqual(self.value("SELECT COUNT(*) FROM activity"), n)

    def test_student_scope(self):
        self.login("maya")
        for url in ["/reports", "/export", "/studio", "/courses/4"]:
            self.assertEqual(self.web.get(url).status_code, 403)
        self.assertEqual(self.post("/courses/4/enroll", student="2").status_code, 403)
        self.assertEqual(self.post("/complete/2").status_code, 403)
        self.assertNotIn(b"Omar Adel", self.web.get("/courses/1").data)

    def test_grade_missing_token(self):
        self.login()
        self.assertEqual(self.web.post("/grades/1", data={"score": "96"}).status_code, 400)
        self.assertEqual(self.value("SELECT score FROM grades WHERE enrollment_id=1"), 84)

    def test_invalid_mark_and_foreign_key(self):
        self.login()
        self.assertEqual(self.post("/grades/1", score="110").status_code, 400)
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE grades SET score=110 WHERE enrollment_id=1")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO enrollments(student_id,course_id) VALUES(99,1)")

    @patch("assistant.urlopen")
    def test_no_consent_no_request(self, send):
        self.login()
        self.post("/studio", kind="summary", course="1", mode="live")
        send.assert_not_called()


class System(Fixture):
    def test_health_and_logout(self):
        self.assertEqual(self.web.get("/health").json["status"], "ok")
        self.login()
        for url in ["/", "/reports", "/courses/4", "/studio"]:
            self.assertEqual(self.web.get(url).status_code, 200)
        self.post("/logout")
        self.assertEqual(self.web.get("/").location, "/login")

    def test_both_offline_drafts_and_empty_feedback(self):
        self.login()
        for kind, expected in [("quiz", b"Show answer"), ("summary", b"3 of 5")]:
            self.assertIn(expected, self.post("/studio", kind=kind, course="1").data)
        self.assertIn(b"Add feedback", self.post("/studio", kind="summary", course="4").data)


class Acceptance(Fixture):
    def test_teacher_enrolls_and_student_receives_grade(self):
        self.login()
        self.post("/courses/4/enroll", student="9")
        eid = self.value("SELECT id FROM enrollments WHERE student_id=9")
        self.post(f"/grades/{eid}", score="93", feedback="Explain the median.")
        self.post("/logout")
        self.login("hana")
        page = self.web.get("/courses/4").data
        self.assertIn(b"93%", page)
        self.assertIn(b"Explain the median.", page)
        self.assertNotIn(b'name="score"', page)
        for _ in range(2):
            self.post(f"/complete/{eid}")
        self.assertEqual(
            self.value("SELECT COUNT(*) FROM activity WHERE event='Completed lesson'"), 11
        )
        self.assertIn(b"Lesson completed", self.web.get("/courses/4").data)
