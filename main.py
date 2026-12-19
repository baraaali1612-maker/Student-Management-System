students = []

def add_student(name, student_id):
    if not name or not student_id:
        return "Invalid data"

    students.append({
        "name": name,
        "id": student_id
    })
    return "Student added successfully"


def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return "Student deleted successfully"

    return "Student not found"


def search_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student

    return None


def display_students():
    return students


if __name__ == "__main__":
    print("Student Management System")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        student_id = input("Enter student ID: ")
        print(add_student(name, student_id))

    elif choice == "2":
        print(display_students())

    elif choice == "3":
        student_id = input("Enter student ID: ")
        print(search_student(student_id))

    elif choice == "4":
        student_id = input("Enter student ID: ")
        print(delete_student(student_id))

    else:
        print("Invalid choice")
