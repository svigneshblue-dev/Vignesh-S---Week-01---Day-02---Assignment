
def calculate_grade(mark):
    """Calculate grade using the required grading scale."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student(students):
    """Add a student with input validation."""

    # Get student name
    while True:
        name = input("Enter student name (0 to cancel): ").strip()

        if name == "0":
            print("Returning to menu.")
            return

        if not name:
            print("Error: Name cannot be empty.")
            continue

        break

    # Get student gender
    while True:
        gender = input("Enter gender (M/F): ").strip().upper()

        if gender in ["M", "F"]:
            break
        else:
            print("Error: Please enter M or F.")

    # Get student mark
    while True:
        try:
            mark = float(input("Enter mark (0-100): "))

            if not 0 <= mark <= 100:
                print("Error: Mark must be between 0 and 100.")
                continue

            break

        except ValueError:
            print("Error: Please enter a valid numeric mark.")

    # Calculate grade
    grade = calculate_grade(mark)

    # Store student details
    students.append({
        "name": name,
        "gender": gender,
        "mark": mark,
        "grade": grade
    })

    print(f"\n{name} added successfully!")
    print(f"Gender: {gender}")
    print(f"Mark: {mark:.2f}")
    print(f"Grade: {grade}")


def show_students(students):
    """Display student records and class statistics."""

    if not students:
        print("\nNo student records available.")
        return

    print("\n" + "=" * 75)
    print("                      STUDENT GRADING REPORT")
    print("=" * 75)

    print(
        f"{'NAME':<25}"
        f"{'GENDER':<15}"
        f"{'MARK':>15}"
        f"{'GRADE':>15}"
    )

    print("-" * 75)

    for student in students:
        print(
            f"{student['name']:<25}"
            f"{student['gender']:<15}"
            f"{student['mark']:>15.2f}"
            f"{student['grade']:>15}"
        )

    print("-" * 75)

    # Calculate class statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("\nCLASS STATISTICS")
    print("-" * 35)
    print(f"Number of students : {len(students)}")
    print(f"Class average      : {average:.2f}")
    print(f"Highest mark       : {highest:.2f}")
    print(f"Lowest mark        : {lowest:.2f}")
    print("=" * 75)


def main():
    students = []

    while True:
        print("\n========== STUDENT GRADING SYSTEM ==========")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Quit")
        print("============================================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            show_students(students)

        elif choice == "3":
            print("\nThank you for using the grading system!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2, or 3.")


# Run program safely
if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram terminated safely. Goodbye!")
