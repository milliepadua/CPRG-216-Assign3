"""
Names: Vitor Peixoto, Millie Padua, Qusai Alotaiki
Date: December 2025
Assignment 3: Student Registry Program
"""

# ----------------------------
# Student
# ----------------------------
class Student:
    def __init__(self, student_id, first_name, last_name, gpa, semester):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.gpa = float(gpa)
        self.semester = int(semester)

    def __str__(self):
        # Use tabs so columns line up nicely in console
        return f"{self.student_id}\t{self.first_name}\t{self.last_name}\t{self.gpa:.1f}\t{self.semester}"


# ----------------------------
# Load Data From File
# ----------------------------
def load_data():
    student = []
    try:
        with open("data.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                student_id, first_name, last_name, gpa, semester = line.split(",")
                student.append(Student(int(student_id), first_name, last_name, float(gpa), int(semester)))
    except FileNotFoundError:
        # No existing file yet, start with empty inventory
        pass
    return student


# ----------------------------
# Save Data To File
# ----------------------------
def save_data(student):
    with open("data.txt", "w") as f:
        for s in student:
            f.write(f"{s.student_id},{s.first_name},{s.last_name},{s.gpa},{s.semester}\n")
    print("Data saved to local file successfully!")


# ----------------------------
# Add Student
# ----------------------------
def add_student(student):
    while True:
        print("\nEnter id of the student, followed by the student's information.")
        student_id = int(input("Id:\n"))
        first_name = input("First name:\n")
        last_name = input("Last name:\n")
        gpa = float(input("GPA:\n"))
        semester = int(input("Semester:\n"))
        

        # First, check for duplicate ID
        duplicate_id = any(s.student_id == student_id for s in student)

        # Second, check for duplicate name
        duplicate_name = any(
            s.first_name == first_name and s.last_name == last_name
            and s.gpa == gpa and s.semester == semester
            for s in student)

        if duplicate_id:
            print("Incorrect Id. Id already exist in the system.")
        elif duplicate_name:
            print("The student already enrolled. No action is required..")
        else:
            student.append(Student(student_id, first_name, last_name, float(gpa), int(semester)))
            print("Student Enrolled in the system")
            print(student[-1])

        more = input("Do you want to add more students? y(yes)/n(no)\n")
        if more.lower() != "y":
            return
        
# ----------------------------
# Search Student
# ----------------------------
def search_student(student):
    while True:
        print("To search using the Id enter 1. To search using the first name and last name enter 2. Enter -1 to return to the previous menu")
        choice = int(input(""))

        if choice == -1:
            return

        elif choice == 1:
            student_id = int(input("Please Enter the student id: \n"))
            found = next((s for s in student if s.student_id == student_id), None)
            if found:
                print("Student found ", found)
            else:
                print("Student not found")

        elif choice == 2:
            first_name = input("Please Enter the first name of the student\n")
            last_name = input("Please Enter the last name of the student\n")
            found = next((s for s in student if s.first_name == first_name and s.last_name == last_name), None)
            if found:
                print("Student found ", found)
            else:
                print("Student not found")


# ----------------------------
# Edit Student
# ----------------------------
def edit_student(student):
    while True:
        print("Enter the id of the student. Enter -1 to return to the previous menu \n")
        student_id = int(input(""))

        if student_id == -1:
            return
        else:
            target = next((s for s in student if s.student_id == student_id), None)
            if not target:
                # If id not found, just ask again (test plan doesn't show an error)
                continue
            else:
                first_name = input("First Name:\n")
                last_name = input("Last Name: \n")
                gpa = float(input("GPA:\n"))
                semester = int(input("Semester:\n"))

                target.first_name = first_name
                target.last_name = last_name
                target.gpa = gpa
                target.semester = semester

            print(f"Student's new info is {target}")


# ----------------------------
# Remove Student
# ----------------------------
def remove_student(student):
    while True:
        print("Enter id of the student that you want to remove from the students' registry")
        student_id = int(input("Student id:\n"))

        found = next((s for s in student if s.student_id == student_id), None)

        if found:
            student.remove(found)
            print("student removed")
        else:
            print("Student not found")

        more = input("Do you want to remove more students? y(yes)/n(no) ")
        if more.lower() != "y":
            return


# ----------------------------
# Print Student List
# ----------------------------
def print_student(student):
    for s in student:
        print(s)


