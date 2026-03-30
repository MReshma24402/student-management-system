students = []

def add_student():
    name = input("Name: ")
    age = input("Age: ")
    department = input("Department: ")
    email = input("Email: ")

    student = {
        "id": len(students) + 1,
        "name": name,
        "age": age,
        "department": department,
        "email": email
    }

    students.append(student)
    print("Student Added Successfully")

def view_students():
    if not students:
        print("No students found")
        return

    for student in students:
        print(student)

def update_student():
    sid = int(input("Enter Student ID: "))
    
    for student in students:
        if student["id"] == sid:
            student["name"] = input("New Name: ")
            student["age"] = input("New Age: ")
            student["department"] = input("New Department: ")
            student["email"] = input("New Email: ")
            print("Student Updated Successfully")
            return

    print("Student Not Found")

def delete_student():
    sid = int(input("Enter Student ID to delete: "))
    
    for student in students:
        if student["id"] == sid:
            students.remove(student)
            print("Student Deleted Successfully")
            return

    print("Student Not Found")

def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()