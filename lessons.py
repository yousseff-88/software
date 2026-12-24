"""Each course has a short reading and four terms for practice."""

LESSONS = {
    "DB101": (
        "Database Systems",
        "Relational keys",
        {
            "Primary key": "Identifies one row uniquely within a table.",
            "Foreign key": "References a key in a related table.",
            "JOIN": "Combines related rows from tables in a query.",
            "WHERE": "Filters rows before grouping.",
        },
    ),
    "SE201": (
        "Software Engineering",
        "Working in Scrum",
        {
            "Sprint": "A fixed period for creating a usable increment of work.",
            "Product backlog": "An ordered list of improvements needed for the product.",
            "Daily Scrum": "A short meeting for developers to inspect progress toward the sprint goal.",
            "Retrospective": "A meeting to plan improvements to the team's way of working.",
        },
    ),
    "PY102": (
        "Python Basics",
        "Program building blocks",
        {
            "Variable": "A name that refers to a value.",
            "Loop": "Repeats a block of instructions.",
            "Function": "A reusable block of code that can accept arguments.",
            "List": "An ordered, changeable collection of items.",
        },
    ),
    "DA210": (
        "Data Analytics",
        "Descriptive statistics",
        {
            "Mean": "The sum of all values divided by the number of values.",
            "Median": "The middle value of sorted data, averaging the middle pair for an even count.",
            "Mode": "A value with the highest frequency in a dataset.",
            "Range": "The largest value minus the smallest value.",
        },
    ),
}
