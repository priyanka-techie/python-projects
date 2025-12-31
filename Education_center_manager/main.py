# main.py
print("MAIN STARTED")

from data import students, courses
from student_manager import add_student, list_students
from course_manager import add_course, list_courses


while True:
    print("\n=== Education Center Manager ===")
    print("1. Add Student")
    print("2. List Students")
    print("3. Add Course")
    print("4. List Courses")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Calling add_student() ✅")
        add_student(students)

    elif choice == "2":
        print("Calling list_students() ✅")
        list_students(students)

    elif choice == "3":
        print("Calling add_course() ✅")
        add_course(courses)

    elif choice == "4":
        print("Calling list_courses() ✅")
        list_courses(courses)

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice")

    input("\nPress Enter to continue...")


