"""Core logic: managing students and grades.

Data model (dictionary of dictionaries):
    {"S001": {"name": "Ana", "grades": [90, 85.5]}, ...}
"""

# Tuple of (minimum average, letter) pairs, highest first.
GRADE_BANDS = ((90, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F"))


def add_student(students, student_id, name):
    """Add a new student. Raise ValueError on bad or duplicate input."""
    student_id, name = student_id.strip().upper(), name.strip()
    if not student_id or not name:
        raise ValueError("ID and name cannot be empty.")
    if student_id in students:
        raise ValueError(f"Student ID '{student_id}' already exists.")
    students[student_id] = {"name": name, "grades": []}


def remove_student(students, student_id):
    """Remove a student. Raise KeyError if not found."""
    del students[student_id.strip().upper()]


def validate_grade(text):
    """Convert text to a float between 0 and 100, else raise ValueError."""
    grade = float(text)  # raises ValueError for non-numeric text
    if not 0 <= grade <= 100:
        raise ValueError("Grade must be between 0 and 100.")
    return grade


def add_grade(students, student_id, grade):
    """Append a grade to a student's list. Raise KeyError if not found."""
    students[student_id.strip().upper()]["grades"].append(grade)


def compute_average(grades):
    """Return the average of a list of grades (0.0 if empty)."""
    return sum(grades) / len(grades) if grades else 0.0


def letter_for(average):
    """Return the letter grade for an average."""
    for minimum, letter in GRADE_BANDS:
        if average >= minimum:
            return letter
    return "F"


def ranking(students):
    """Return a list of (id, name, average) tuples, best average first."""
    rows = [(sid, info["name"], compute_average(info["grades"]))
            for sid, info in students.items()]
    return sorted(rows, key=lambda row: row[2], reverse=True)
