# Global list to store all student records
students = []  # List of dictionaries


def display_menu():
    """Show the main menu and return the user's choice."""
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Display Students")
    print("4. Search Student")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")
    return choice.strip()


def find_student_index(student_id):
    """Return the index of a student in the list by Student ID tuple, or None if not found."""
    for index, student in enumerate(students):
        if student["id"] == student_id:
            return index
    return None


def add_student():
    """Add a new student record to the students list."""
    print("\n--- Add Student ---")
    raw_id = input("Enter Student ID: ").strip()
    if not raw_id:
        print("Error: Student ID cannot be empty.")
        return

    if not raw_id.isdigit():
        print("Error: Student ID must contain only numbers.")
        return

    # Use a tuple for immutable Student ID
    student_id = (raw_id,)

    if find_student_index(student_id) is not None:
        print(f"Error: Student with ID {raw_id} already exists.")
        return

    name = input("Enter Name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    age_input = input("Enter Age: ").strip()
    if not age_input.isdigit() or int(age_input) <= 0:
        print("Error: Age must be a positive number.")
        return
    age = int(age_input)

    course = input("Enter Course: ").strip()
    if not course:
        print("Error: Course cannot be empty.")
        return

    skills_input = input("Enter Skills (comma-separated): ").strip()
    skills = set()
    if skills_input:
        # Use a set to store unique skills
        skills = {skill.strip() for skill in skills_input.split(",") if skill.strip()}

    student_record = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "skills": skills,
    }

    students.append(student_record)
    print(f"Success: Student {name} has been added.")


def remove_student():
    """Remove a student record by Student ID."""
    print("\n--- Remove Student ---")
    raw_id = input("Enter Student ID to remove: ").strip()
    if not raw_id:
        print("Error: Student ID cannot be empty.")
        return

    if not raw_id.isdigit():
        print("Error: Student ID must contain only numbers.")
        return

    student_id = (raw_id,)
    index = find_student_index(student_id)
    if index is None:
        print(f"Error: No student found with ID {raw_id}.")
        return

    removed_student = students.pop(index)
    print(f"Success: Student {removed_student['name']} has been removed.")


def display_students():
    """Display all student records in a formatted way."""
    print("\n--- Display Students ---")
    if not students:
        print("No student records available.")
        return

    for student in students:
        student_id = student["id"][0]  # Extract ID from tuple
        skills = ", ".join(sorted(student["skills"])) if student["skills"] else "None"
        print(f"\nStudent ID: {student_id}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Course: {student['course']}")
        print(f"Skills: {skills}")
        print("-----------------------------")


def search_student():
    """Search for a student by ID or name."""
    print("\n--- Search Student ---")
    search_term = input("Enter Student ID or Name: ").strip()
    if not search_term:
        print("Error: Search term cannot be empty.")
        return

    found_students = []
    if search_term.isdigit():
        # Search by numeric Student ID only
        for student in students:
            if student["id"][0] == search_term:
                found_students.append(student)
    else:
        # Search by name (case-insensitive)
        for student in students:
            if student["name"].lower() == search_term.lower():
                found_students.append(student)

    if not found_students:
        print(f"No student found with ID or Name '{search_term}'.")
        return

    for student in found_students:
        student_id = student["id"][0]
        skills = ", ".join(sorted(student["skills"])) if student["skills"] else "None"
        print(f"\nStudent ID: {student_id}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Course: {student['course']}")
        print(f"Skills: {skills}")
        print("-----------------------------")


def main():
    """Main program loop for the student management system."""
    while True:
        choice = display_menu()

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            display_students()
        elif choice == "4":
            search_student()
        elif choice == "5":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
