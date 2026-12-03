"""Student Grade Manager - menu-driven program."""
import students as sm
from storage import load_students, save_students

DATA_FILE = "students.json"

MENU = """
=== Student Grade Manager ===
1. Add student
2. Add grade
3. View student report
4. View ranking
5. Remove student
6. Save and exit
"""


def show_report(records, student_id):
    info = records[student_id.strip().upper()]
    avg = sm.compute_average(info["grades"])
    print(f"{info['name']}: grades={info['grades']} "
          f"average={avg:.2f} letter={sm.letter_for(avg)}")


def show_ranking(records):
    if not records:
        print("No students yet.")
        return
    for place, (sid, name, avg) in enumerate(sm.ranking(records), start=1):
        print(f"{place}. {sid} {name:<15} {avg:6.2f} {sm.letter_for(avg)}")


def handle_choice(choice, records):
    """Run one menu action. Return False when the user chooses to exit."""
    try:
        if choice == "1":
            sm.add_student(records, input("ID: "), input("Name: "))
            print("Student added.")
        elif choice == "2":
            sid = input("ID: ")
            sm.add_grade(records, sid, sm.validate_grade(input("Grade (0-100): ")))
            print("Grade added.")
        elif choice == "3":
            show_report(records, input("ID: "))
        elif choice == "4":
            show_ranking(records)
        elif choice == "5":
            sm.remove_student(records, input("ID: "))
            print("Student removed.")
        elif choice == "6":
            return not save_students(DATA_FILE, records)  # stay open if save fails
        else:
            print("Invalid choice. Enter 1-6.")
    except KeyError:
        print("Error: student ID not found.")
    except ValueError as error:
        print(f"Invalid input: {error}")
    return True


def main():
    records = load_students(DATA_FILE)
    running = True
    while running:
        print(MENU)
        running = handle_choice(input("Choose: ").strip(), records)
    print("Goodbye!")


if __name__ == "__main__":
    main()
