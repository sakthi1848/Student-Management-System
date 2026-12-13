"""Menu-driven Student Management System in Python."""


def read_int(prompt):
    """Read a valid integer from standard input."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid number. Please enter an integer.")


def find_student(students, student_id):
    """Find a student dictionary by ID."""
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def main():
    students = []

    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student  2. View All  3. Search  4. Update  5. Delete  6. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            sid = read_int("Enter Student ID: ")
            if find_student(students, sid):
                print("Student ID already exists.")
                continue
            name = input("Enter Name: ").strip()
            dept = input("Enter Department: ").strip()
            age = read_int("Enter Age: ")
            if not name or not dept or age <= 0:
                print("Invalid student details.")
                continue
            students.append({"id": sid, "name": name, "department": dept, "age": age})
            print("Student added successfully.")

        elif choice == "2":
            if not students:
                print("No student records found.")
            else:
                for s in students:
                    print(f"ID: {s['id']} | Name: {s['name']} | Dept: {s['department']} | Age: {s['age']}")

        elif choice == "3":
            sid = read_int("Enter Student ID to search: ")
            s = find_student(students, sid)
            if s:
                print(f"Found -> ID: {s['id']} | Name: {s['name']} | Dept: {s['department']} | Age: {s['age']}")
            else:
                print("Student not found.")

        elif choice == "4":
            sid = read_int("Enter Student ID to update: ")
            s = find_student(students, sid)
            if not s:
                print("Student not found.")
                continue
            new_name = input("Enter New Name (leave blank to keep): ").strip()
            new_dept = input("Enter New Department (leave blank to keep): ").strip()
            if new_name:
                s["name"] = new_name
            if new_dept:
                s["department"] = new_dept
            print("Student updated.")

        elif choice == "5":
            sid = read_int("Enter Student ID to delete: ")
            s = find_student(students, sid)
            if s:
                students.remove(s)
                print("Student deleted.")
            else:
                print("Student not found.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
