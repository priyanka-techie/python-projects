print("COURSE MANAGER LOADED")

def add_course(courses):
    print("\n--- Add Course ---")
    code = input("Enter course code: ")
    name = input("Enter course name: ")

    course = {
        "code": code,
        "name": name
    }

    courses.append(course)
    print("✅ Course added successfully!")
    print("Current courses:", courses)


def list_courses(courses):
    print("\n--- Course List ---")
    if not courses:
        print("No courses found.")
        return

    for c in courses:
        print(f"Code: {c['code']} | Name: {c['name']}")
