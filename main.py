from enrollment import *

"""For better development and maintenance of the code, the student object is implemented as a python class.
When the application runs, it first loads any existing data from the data file “data.txt”, which should be located in the same directory as the program. 
The program shows then a welcome message and shows the main menu. The main menu has the following options:
•	Add a student
•	Search for student 
•	Edit student info 
•	Remove a student.
•	Print the student list.
•	Save the data to a file.

In your implementation, you have to use the student class and add student objects in a student list. You can also remove any student from that list. (Note: Only the list data structure is used to store the students’ data)
"""



# ----------------------------
# Main Program
# ----------------------------
def main():
    student = load_data()

    print("Welcome to the Students Enrollment System")
    

    continue_program = "y"

    while continue_program.lower() in ("y", "yes"):
        print("What would you like to do today?")
        print("-Add a student? enter 1")
        print("-Search for student? enter 2")
        print("-Edit student info? enter 3")
        print("-Remove a student? enter 4")
        print("-Print the student list? enter 5")
        print("-Save the data to a file? enter 6")

        choice = int(input(""))

        if choice == 1:
            add_student(student)
        elif choice == 2:
            search_student(student)
        elif choice == 3:
            edit_student(student)
        elif choice == 4:
            remove_student(student)
        elif choice == 5:
            print_student(student)
        elif choice == 6:
            save_data(student)
        elif choice == 0:
            break

        print("What you like to continue(y/yes), or exit the program(n/no)?")
        continue_program = input()
    # Program ends here. Data is saved whenever option 6 is chosen.


if __name__ == "__main__":
    main()