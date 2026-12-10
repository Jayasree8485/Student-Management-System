
print("Welcome to Student Management System")
students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")
    print("4. Search Student")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll_no = input("Enter roll number: ")
        department = input("Enter department: ")

        student = {
            "Name": name,
            "Roll Number": roll_no,
            "Department": department
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No student records found.")
        else:
            for student in students:
                print("\n", student)

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
