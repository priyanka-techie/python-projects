# student_manager.py
print("STUDENT MANAGER LOADED")

def add_student(students):
    print("\n--- Add Student ---")

    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ")

    student = {
        "id": student_id,
        "name": name,
        "courses": []
    }

    students.append(student)

    print("✅ Student added successfully!")
    print("Current students:", students)


def list_students(students):
    print("\n--- Student List ---")

    if len(students) == 0:
        print("No students found.")
        return

    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']}")


