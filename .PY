import csv

# Student Class
class Student:
    def __init__(self, roll_no, name, department):
        self.roll_no = roll_no
        self.name = name
        self.department = department
        self.marks = []
        self.attendance = 0

    # Add Marks
    def add_marks(self, mark):
        if 0 <= mark <= 100:
            self.marks.append(mark)
            print("Marks added successfully!")
        else:
            print("Invalid marks!")

    # Calculate Average
    def calculate_average(self):
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)

    # Calculate Grade
    def calculate_grade(self):
        avg = self.calculate_average()

        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"

    # Attendance
    def add_attendance(self):
        self.attendance += 1
        print("Attendance marked!")

    # Display Report
    def display_report(self):
        print("\n--- Student Report ---")
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Marks:", self.marks)
        print("Average:", self.calculate_average())
        print("Grade:", self.calculate_grade())
        print("Attendance:", self.attendance)


# Academic System Class
class AcademicSystem:

    def __init__(self):
        self.students = []

    # Add Student
    def add_student(self):
        roll = input("Enter Roll Number: ")

        if self.search_student(roll, show=False):
            print("Student already exists!")
            return

        name = input("Enter Student Name: ")
        dept = input("Enter Department: ")

        student = Student(roll, name, dept)
        self.students.append(student)

        print("Student added successfully!")

    # Search Student
    def search_student(self, roll, show=True):
        for student in self.students:
            if student.roll_no == roll:
                if show:
                    student.display_report()
                return student

        if show:
            print("Student not found!")

        return None

    # Add Marks
    def enter_marks(self):
        roll = input("Enter Roll Number: ")
        student = self.search_student(roll, False)

        if student:
            try:
                mark = float(input("Enter Marks: "))
                student.add_marks(mark)
            except ValueError:
                print("Please enter valid marks!")
        else:
            print("Student not found!")

    # Attendance
    def attendance(self):
        roll = input("Enter Roll Number: ")
        student = self.search_student(roll, False)

        if student:
            student.add_attendance()
        else:
            print("Student not found!")

    # Display All Students
    def display_all(self):
        for student in self.students:
            student.display_report()

    # Save Records
    def save_records(self):
        try:
            with open("students.csv", "w", newline="") as file:
                writer = csv.writer(file)

                writer.writerow([
                    "Roll No", "Name", "Department",
                    "Marks", "Attendance"
                ])

                for s in self.students:
                    writer.writerow([
                        s.roll_no, s.name, s.department,
                        s.marks, s.attendance
                    ])

            print("Records saved successfully!")

        except OSError:
            print("File error!")


# Main Program
system = AcademicSystem()

while True:

    print("\n===== STUDENT ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Enter Marks")
    print("4. Mark Attendance")
    print("5. Display All Students")
    print("6. Save Records")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        system.add_student()

    elif choice == "2":
        roll = input("Enter Roll Number: ")
        system.search_student(roll)

    elif choice == "3":
        system.enter_marks()

    elif choice == "4":
        system.attendance()

    elif choice == "5":
        system.display_all()

    elif choice == "6":
        system.save_records()

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")