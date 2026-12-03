"""Documented tests: records expected vs actual results to test_log.txt."""
import os
import tempfile
import students as sm
from storage import load_students, save_students


def raises(func, exc, *args):
    try:
        func(*args)
    except exc:
        return True
    return False


def run_tests():
    tmp = os.path.join(tempfile.mkdtemp(), "t.json")
    data = {}
    sm.add_student(data, "s1", "Ana")
    sm.add_grade(data, "S1", 90)
    sm.add_grade(data, "S1", 80)
    sm.add_student(data, "S2", "Ben")
    sm.add_grade(data, "S2", 95)
    save_students(tmp, data)
    bad = os.path.join(os.path.dirname(tmp), "bad.json")
    with open(bad, "w") as f:
        f.write("{not json")

    return [
        ("Normal: average of 90 and 80", 85.0, sm.compute_average(data["S1"]["grades"])),
        ("Boundary: average of 90 -> letter", "A", sm.letter_for(90)),
        ("Boundary: empty grade list average", 0.0, sm.compute_average([])),
        ("Invalid: grade 101 rejected", True, raises(sm.validate_grade, ValueError, "101")),
        ("Invalid: non-numeric grade rejected", True, raises(sm.validate_grade, ValueError, "abc")),
        ("Invalid: duplicate ID rejected", True, raises(sm.add_student, ValueError, data, "S1", "X")),
        ("Invalid: remove unknown ID", True, raises(sm.remove_student, KeyError, data, "S9")),
        ("Ranking order (best first)", ["S2", "S1"], [r[0] for r in sm.ranking(data)]),
        ("File: save then load round-trip", data, load_students(tmp)),
        ("File: missing file returns {}", {}, load_students(tmp + ".nope")),
        ("File: corrupted file returns {}", {}, load_students(bad)),
    ]


if __name__ == "__main__":
    lines, passed = [], 0
    for i, (name, expected, actual) in enumerate(run_tests(), 1):
        ok = expected == actual
        passed += ok
        lines.append(f"Test {i}: {name}\n  Expected: {expected}\n  Actual:   {actual}\n"
                     f"  Result:   {'PASS' if ok else 'FAIL'}\n")
    lines.append(f"{passed}/{len(lines)} tests passed")
    report = "\n".join(lines)
    print(report)
    with open("test_log.txt", "w", encoding="utf-8") as f:
        f.write(report)
