# Day 22 - Student Management System
# Author: Momina Raheel
# Description: A simple student management system using OOP in Python.

class Student:
    def __init__(self, roll_no, name, age, course):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        return f"Roll No: {self.roll_no}, Name: {self.name}, Age: {self.age}, Course: {self.course}"


class StudentManagementSystem:
    def __init__(self):
        self.students = []  # list to store student objects

    # Add new student
    def add_student(self, roll_no, name, age, course):
        student = Student(roll_no, name, age, course)
        self.students.append(student)
        print("✅ Student added successfully!")

    # View all students
    def view_students(self):
        if not self.students:
            print("❌ No students found.")
        else:
            print("\n--- Student List ---")
            for student in self.students:
                print(student.display())

    # Search by roll number
    def search_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                print("✅ Student found:")
                print(student.display())
                return
        print("❌ Student not found.")

    # Delete by roll number
    def delete_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("🗑️ Student deleted successfully!")
                return
        print("❌ Student not found.")


# -------- Program Execution --------
system = StudentManagementSystem()

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll No")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")
        system.add_student(roll_no, name, age, course)

    elif choice == "2":
        system.view_students()

    elif choice == "3":
        roll_no = input("Enter Roll No to search: ")
        system.search_student(roll_no)

    elif choice == "4":
        roll_no = input("Enter Roll No to delete: ")
        system.delete_student(roll_no)

    elif choice == "5":
        print("👋 Exiting... Goodbye!")
        break

    else:
        print("❌ Invalid choice! Please enter between 1-5.")
