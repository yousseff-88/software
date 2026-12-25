"""EduTrack routes. Start here, then follow a route into its template or SQL."""

import logging
import os
import secrets
import sqlite3
import time
from datetime import timedelta
from pathlib import Path

from flask import (
    Flask,
    abort,
    flash,
    g,
    redirect,
    render_template,
    request,
    send_file,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

import assistant
from database import ROOT, connect, export_zip, log_event, reports, save_grade, setup
from lessons import LESSONS

# A missing username still goes through a password check.
DUMMY_HASH = generate_password_hash(secrets.token_hex(16))


def parse_mark(text):
    if not text.isascii() or not text.isdigit() or len(text) > 3 or int(text) > 100:
        raise ValueError("Enter a whole number from 0 to 100.")
    return int(text)


def create_app(db_path=None):
    app = Flask(__name__)
    path = Path(db_path or os.environ.get("EDUTRACK_DB", ROOT / "data/edutrack.sqlite"))
    setup(path)
    app.config.update(
        SECRET_KEY=os.getenv("SECRET_KEY") or secrets.token_hex(32),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        PERMANENT_SESSION_LIFETIME=timedelta(minutes=45),
        MAX_CONTENT_LENGTH=16384,
    )
    app.logger.setLevel(logging.INFO)
    app.logger.propagate = False

    @app.before_request
    def identify():
        g.started = time.monotonic()
        if request.endpoint == "static":
            return
        g.db = connect(path)
        g.user = g.db.execute(
            "SELECT * FROM users WHERE id=?", (session.get("uid"),)
        ).fetchone()
        if request.endpoint not in ("login", "health") and not g.user:
            return redirect(url_for("login"))
        if "csrf" not in session and request.endpoint != "health":
            session["csrf"] = secrets.token_hex(24)
        if request.method == "POST":
            submitted = request.form.get("csrf", "")
            if not secrets.compare_digest(submitted.encode(), session["csrf"].encode()):
                abort(400, "Form expired. Reload the page and try again.")

    @app.teardown_request
    def close(error):
        if "db" in g:
            g.db.close()

    @app.after_request
    def record(response):
        response.headers.update(
            {
                "X-Frame-Options": "DENY",
                "X-Content-Type-Options": "nosniff",
                "Content-Security-Policy": "default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'",
                "Cache-Control": "no-store",
            }
        )
        if request.endpoint != "static":
            app.logger.info(
                "%s endpoint=%s status=%d time_ms=%.1f",
                request.method,
                request.endpoint,
                response.status_code,
                1000 * (time.monotonic() - g.started),
            )
        return response

    def teacher_only():
        if g.user["role"] != "teacher":
            abort(403, "This page is for teachers only.")

    def courses_for_user():
        # A student's filter is applied BEFORE computing any totals.
        where = "" if g.user["role"] == "teacher" else "WHERE e.student_id=:uid"
        return g.db.execute(
            f"""SELECT c.*, COUNT(e.id) AS enrolled, COUNT(g.score) AS marked,
              ROUND(AVG(g.score),1) AS mean, COUNT(a.id) AS completed
              FROM courses c LEFT JOIN enrollments e ON c.id=e.course_id
              LEFT JOIN grades g ON g.enrollment_id=e.id
              LEFT JOIN activity a ON a.enrollment_id=e.id AND a.event='Completed lesson'
              {where} GROUP BY c.id ORDER BY c.id""",
            {"uid": g.user["id"]},
        ).fetchall()

    @app.errorhandler(400)
    @app.errorhandler(403)
    @app.errorhandler(404)
    @app.errorhandler(409)
    def show_problem(error):
        return render_template("problem.html", error=error), error.code

    @app.get("/health")
    def health():
        g.db.execute("SELECT id FROM courses LIMIT 1").fetchone()
        return {"status": "ok", "database": "ready"}

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            user = g.db.execute(
                "SELECT * FROM users WHERE username=?",
                (request.form.get("username", "").strip(),),
            ).fetchone()
            valid = check_password_hash(
                user["password_hash"] if user else DUMMY_HASH, request.form.get("password", "")
            )
            if valid and user:
                session.clear()
                session.permanent = True
                session["uid"] = user["id"]
                session["csrf"] = secrets.token_hex(24)
                return redirect(url_for("home"))
            flash("Check your username and password.")
            return render_template("login.html"), 401
        return render_template("login.html")

    @app.post("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.get("/")
    def home():
        teacher = g.user["role"] == "teacher"
        where = "" if teacher else "WHERE e.student_id=:uid"
        events = g.db.execute(
            f"""SELECT a.*,s.name,c.code FROM activity a
                  JOIN enrollments e ON e.id=a.enrollment_id JOIN students s ON s.id=e.student_id
                  JOIN courses c ON c.id=e.course_id {where} ORDER BY a.id DESC LIMIT 6""",
            {"uid": g.user["id"]},
        ).fetchall()
        students = (
            g.db.execute("SELECT COUNT(*) FROM students").fetchone()[0] if teacher else None
        )
        return render_template(
            "home.html", courses=courses_for_user(), events=events, students=students
        )

    @app.get("/courses/<int:cid>")
    def course(cid):
        item = g.db.execute("SELECT * FROM courses WHERE id=?", (cid,)).fetchone()
        if not item:
            abort(404)
        if g.user["role"] == "student":
            row = g.db.execute(
                """SELECT e.id,g.score,g.feedback,
                    EXISTS(SELECT 1 FROM activity WHERE enrollment_id=e.id
                           AND event='Completed lesson') AS done
                    FROM enrollments e LEFT JOIN grades g ON g.enrollment_id=e.id
                    WHERE e.course_id=? AND e.student_id=?""",
                (cid, g.user["id"]),
            ).fetchone()
            if not row:
                abort(403, "You are not enrolled in this course.")
            return render_template(
                "lesson.html", course=item, record=row, terms=LESSONS[item["code"]][2]
            )
        roster = g.db.execute(
            """SELECT s.name,e.id,g.score,g.feedback,
                EXISTS(SELECT 1 FROM activity WHERE enrollment_id=e.id
                       AND event='Completed lesson') AS done
                FROM enrollments e JOIN students s ON s.id=e.student_id
                LEFT JOIN grades g ON e.id=g.enrollment_id WHERE e.course_id=?
                ORDER BY s.name""",
            (cid,),
        ).fetchall()
        available = g.db.execute(
            """SELECT * FROM students WHERE id NOT IN
                     (SELECT student_id FROM enrollments WHERE course_id=?) ORDER BY name""",
            (cid,),
        ).fetchall()
        return render_template("course.html", course=item, roster=roster, available=available)

    @app.post("/courses/<int:cid>/enroll")
    def enroll(cid):
        teacher_only()
        try:
            with g.db:
                eid = g.db.execute(
                    "INSERT INTO enrollments(course_id,student_id) VALUES(?,?)",
                    (cid, request.form.get("student")),
                ).lastrowid
                log_event(g.db, eid, g.user["id"], "Enrolled")
        except sqlite3.IntegrityError:
            abort(409, "Check the student, course and existing enrollments.")
        flash("Student enrolled.")
        return redirect(url_for("course", cid=cid))

    @app.post("/grades/<int:eid>")
    def grade(eid):
        teacher_only()
        try:
            score = parse_mark(request.form.get("score", ""))
        except ValueError as error:
            abort(400, str(error))
        note = request.form.get("feedback", "").strip()
        if len(note) > 400:
            abort(400, "Keep feedback within 400 characters.")
        with g.db:
            g.db.execute("BEGIN IMMEDIATE")
            row = g.db.execute(
                "SELECT course_id FROM enrollments WHERE id=?", (eid,)
            ).fetchone()
            if not row:
                abort(404)
            save_grade(g.db, eid, score, note, g.user["id"])
        flash("Grade saved. The student can now see it.")
        return redirect(url_for("course", cid=row["course_id"]))

    @app.post("/complete/<int:eid>")
    def complete(eid):
        row = g.db.execute(
            "SELECT course_id FROM enrollments WHERE id=? AND student_id=?", (eid, g.user["id"])
        ).fetchone()
        if not row or g.user["role"] != "student":
            abort(403, "You can only complete your own lessons.")
        with g.db:
            g.db.execute(
                """INSERT OR IGNORE INTO activity(enrollment_id,actor_id,event)
                            VALUES(?,?,'Completed lesson')""",
                (eid, g.user["id"]),
            )
        flash("Lesson completed.")
        return redirect(url_for("course", cid=row["course_id"]))

    @app.get("/reports")
    def report():
        teacher_only()
        titles = [
            "Scores below 70",
            "Course totals",
            "Courses per student",
            "At least two completions",
        ]
        return render_template("reports.html", sections=zip(titles, reports(g.db)))

    @app.get("/export")
    def export():
        teacher_only()
        return send_file(
            export_zip(g.db), as_attachment=True, download_name="EduTrack_Analytics.zip"
        )


    @app.route("/studio", methods=["GET", "POST"])
    def studio():
        teacher_only()
        courses = courses_for_user()

        cid = request.values.get("course", 1, type=int)

        course = next(
            (c for c in courses if c["id"] == cid),
            None
        )

        if not course:
            abort(404)

        kind = request.form.get("kind", "quiz")

        if kind not in assistant.PROMPTS:
            abort(400)

        mode = request.form.get("mode", "offline")

        # Preserve compatibility with original OpenAI tests.
        if mode == "live":
            mode = "openai"

        if mode not in ("offline", "openai", "groq"):
            abort(400, "Unsupported AI provider.")

        live = mode != "offline"
        provider = mode if live else "openai"

        openai_ready = bool(
            os.getenv("OPENAI_API_KEY", "").strip()
        )

        groq_ready = bool(
            os.getenv("GROQ_API_KEY", "").strip()
        )

        provider_ready = {
            "offline": True,
            "openai": openai_ready,
            "groq": groq_ready
        }

        provider_labels = {
            "offline": "Offline",
            "openai": "OpenAI GPT API",
            "groq": "Groq GPT-OSS"
        }

        draft = None

        notes = [
            r[0]
            for r in g.db.execute(
                """SELECT g.feedback FROM grades g
                 JOIN enrollments e ON e.id=g.enrollment_id
                 WHERE e.course_id=? AND g.feedback!=''
                 ORDER BY e.id""",
                (cid,),
            )
        ]

        if request.method == "POST":

            content = (
                LESSONS[course["code"]][2]
                if kind == "quiz"
                else notes
            )

            if not content:
                flash(
                    "Add feedback to at least one grade first."
                )

            elif live and request.form.get("consent") != "yes":
                flash(
                    "Confirm the material is safe to send "
                    "before using GPT."
                )

            elif live and not provider_ready[mode]:
                flash(
                    "The selected AI provider is not configured. "
                    "Set its API key or choose offline."
                )

            else:
                try:
                    draft = assistant.generate(
                        kind,
                        content,
                        live=live,
                        provider=provider
                    )

                except (
                    OSError,
                    ValueError,
                    KeyError,
                    TypeError,
                    IndexError,
                    AttributeError
                ):
                    flash(
                        "No usable GPT draft. Check the key, "
                        "network and model, or choose offline."
                    )

        return render_template(
            "studio.html",
            courses=courses,
            course=course,
            kind=kind,
            live=live,
            draft=draft,
            notes=notes,
            ready=openai_ready,
            mode=mode,
            provider=provider,
            provider_label=provider_labels[mode],
            openai_ready=openai_ready,
            groq_ready=groq_ready
        )


    return app


if __name__ == "__main__":
    from waitress import serve

    port = int(os.getenv("PORT", "5000"))
    print(f"Go to http://127.0.0.1:{port} in your browser. Stop with Ctrl+C.", flush=True)
    serve(create_app(), host=os.getenv("EDUTRACK_HOST", "127.0.0.1"), port=port, threads=6)
