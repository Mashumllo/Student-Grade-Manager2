"""File handling: save and load student records as JSON."""
import json


def load_students(path):
    """Return the student dict from `path`; return {} if missing or corrupt."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Note: '{path}' not found. Starting with empty records.")
    except json.JSONDecodeError:
        print(f"Warning: '{path}' is corrupted. Starting with empty records.")
    return {}


def save_students(path, students):
    """Write students to `path`. Return True on success, False on failure."""
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        return True
    except OSError as error:
        print(f"Error: could not save file ({error}).")
        return False
