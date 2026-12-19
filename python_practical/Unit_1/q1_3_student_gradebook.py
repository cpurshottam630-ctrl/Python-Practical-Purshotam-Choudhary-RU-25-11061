# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 1 | Question: 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("Sub1", "Sub2", "Sub3", "Sub4")
PASS_MARK = 40


def letter_grade(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


def read_students(n):
    students = []
    for i in range(1, n + 1):
        print(f"\n--- Student {i} ---")
        roll_no = int(input("Roll no: "))
        name = input("Name: ").strip()
        marks = []
        for s in SUBJECTS:
            while True:
                try:
                    m = float(input(f"Marks in {s} (0-100): "))
                    if 0 <= m <= 100:
                        break
                    print("  Marks must be between 0 and 100.")
                except ValueError:
                    print("  Enter a valid number.")
            marks.append(m)
        students.append((roll_no, name, tuple(marks)))
    return tuple(students)          # nested tuple of tuples


def main():
    n = int(input("Number of students: "))
    students = read_students(n)

    results = []                    # (roll, name, total, pct, grade, all_pass)
    for roll_no, name, marks in students:      # tuple unpacking
        total = sum(marks)
        pct = total / len(marks)
        all_pass = all(m >= PASS_MARK for m in marks)
        results.append((roll_no, name, total, pct, letter_grade(pct), all_pass))

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<16}{'Total':>8}{'Pct':>9}{'Grade':>7}{'Pass All':>10}")
    print("-" * 62)
    for roll, name, total, pct, grade, ok in results:
        print(f"{roll:<6}{name:<16}{total:>8.1f}{pct:>8.2f}%{grade:>7}{'Yes' if ok else 'No':>10}")
    print("=" * 62)

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"Class topper  : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    columns = zip(*(s[2] for s in students))   # transpose marks
    for subject, col in zip(SUBJECTS, columns):
        print(f"  {subject}: {sum(col) / len(col):.2f}")

    print(f"\nStudents passing all subjects: {sum(1 for r in results if r[5])}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")
    print("Ranked tuple:", ranked)


if __name__ == "__main__":
    main()
