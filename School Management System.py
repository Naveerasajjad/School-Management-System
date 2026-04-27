# School Management System
print("\n===== SCHOOL MANAGEMENT SYSTEM =====")
def add_employee():
    name = input("Enter Employee Name: ")
    status = input("Enter Status (Teacher / Worker / Principal): ")
    salary = float(input("Enter Salary: "))
    
    print("\n--- Employee Details ---")
    print("Name:", name)
    print("Status:", status)
    print("Salary:", salary)

def add_student():
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    
    print("\n--- Student Details ---")
    print("Name:", name)
    print("Roll Number:", roll)

def exam_office():
    name = input("Enter Student Name: ")
    result = input("Enter Result (Pass/Fail): ")
    attendance = input("Enter Attendance (%): ")
    
    print("\n--- Exam Record ---")
    print("Name:", name)
    print("Result:", result)
    print("Attendance:", attendance)


while True:
    print("1. Add Employee")
    print("2. Add Student")
    print("3. Exam Office")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        add_student()

    elif choice == "3":
        exam_office()

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")             