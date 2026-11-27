import csv

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    marks = tuple(map(float, input("Enter marks for 3 subjects (space-separated): ").split()))
    
    student_data = [roll, name, dept] + list(marks)
    
    with open("students.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(student_data)
    print("Student record added to CSV file successfully.")

def view_students():
    try:
        with open("students.csv", "r") as file:
            reader = csv.reader(file)
            print("\n--- Student Records from CSV ---")
            for row in reader:
                if row:
                    print(f"Roll: {row[0]} | Name: {row[1]} | Dept: {row[2]} | Marks: {row[3:]}")
    except FileNotFoundError:
        print("No records found. Please add a student first.")

while True:
    print("\n1. Add Student Record")
    print("2. View All Student Records")
    print("3. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice.")