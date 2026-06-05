# Student Management System

A beginner-friendly Python project demonstrating core data structure usage through a simple student management application.

## Features
- Add Student
- Remove Student
- Display Students
- Search Student
- Menu-driven interface
- Graceful handling of invalid inputs

## Data Structures Used
- List: stores all student records in memory.
- Dictionary: stores each student's details such as name, age, course, and skills.
- Tuple: stores immutable Student ID values.
- Set: stores unique student skills without duplicates.

## How to Run
1. Open the workspace in VS Code.
2. Run the script using your Python interpreter:

```bash
python student_management.py
```

## Sample Input / Output
```
===== Student Management System =====
1. Add Student
2. Remove Student
3. Display Students
4. Search Student
5. Exit
Enter your choice (1-5): 1

--- Add Student ---
Enter Student ID: S001
Enter Name: Alice
Enter Age: 21
Enter Course: Computer Science
Enter Skills (comma-separated): Python, Git
Success: Student Alice has been added.

===== Student Management System =====
1. Add Student
2. Remove Student
3. Display Students
4. Search Student
5. Exit
Enter your choice (1-5): 3

--- Display Students ---

Student ID: S001
Name: Alice
Age: 21
Course: Computer Science
Skills: Git, Python
-----------------------------

===== Student Management System =====
1. Add Student
2. Remove Student
3. Display Students
4. Search Student
5. Exit
Enter your choice (1-5): 5
Exiting Student Management System. Goodbye!
```

## Project Description for GitHub / LinkedIn
A simple Student Management System built with core Python concepts. This beginner-friendly project uses lists, dictionaries, tuples, and sets to model student data while providing a clean command-line interface. It is ideal for showcasing Python fundamentals, data structure usage, and user input handling.
