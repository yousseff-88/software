-- PK identifies one row. FK points to an existing row in another table.
PRAGMA foreign_keys = ON;
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('teacher','student'))
);
CREATE TABLE students (
    id INTEGER PRIMARY KEY REFERENCES users(id),
    name TEXT NOT NULL
);
CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    code TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    topic TEXT NOT NULL
);
CREATE TABLE enrollments (
    id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id),
    course_id INTEGER NOT NULL REFERENCES courses(id),
    joined_on TEXT NOT NULL DEFAULT CURRENT_DATE,
    UNIQUE(student_id, course_id)
);
-- One current course mark per enrollment. NULL is represented by no row.
CREATE TABLE grades (
    enrollment_id INTEGER PRIMARY KEY REFERENCES enrollments(id),
    score INTEGER NOT NULL CHECK(typeof(score)='integer' AND score BETWEEN 0 AND 100),
    feedback TEXT NOT NULL CHECK(length(feedback)<=400),
    teacher_id INTEGER NOT NULL REFERENCES users(id),
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE activity (
    id INTEGER PRIMARY KEY,
    enrollment_id INTEGER NOT NULL REFERENCES enrollments(id),
    actor_id INTEGER NOT NULL REFERENCES users(id),
    event TEXT NOT NULL CHECK(event IN ('Enrolled','Opened lesson','Completed lesson','Saved grade')),
    old_score INTEGER,
    new_score INTEGER,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE UNIQUE INDEX one_completion ON activity(enrollment_id) WHERE event='Completed lesson';
CREATE INDEX activity_by_enrollment ON activity(enrollment_id, event);
CREATE INDEX course_roster ON enrollments(course_id);
