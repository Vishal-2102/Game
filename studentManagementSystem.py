students={}
def save_students():
    roll=input("enter the roll number: ")
    name=input("enter the name: ")
    course=input("enter the course: ")
    cgpa=float(input("enter the cgpa: "))

    students[roll]= {
        "name":name,
        "course":course,
        "cgpa":cgpa,
    }
    print("student added succesfully")

def display_students():
    if len(students)==0:
        print("no student is added")
    else:
        print("\n student records")
        for roll,details in students.items():
            print("__________________")
            print("roll=",roll)
            print("name:",details["name"])
            print("course:", details["course"])
            print("cgpa:", details["cgpa"])

def search_student():
    roll=input("enter the roll number: ")
    if roll in students:

        details=students[roll]
        print("student data found")
        print("Name:", details["name"])
        print("Course:", details["course"])
        print("CGPA:", details["cgpa"])
    else:
        print("student not fount")

def delete_student():
    roll=input("enter the student roll:  ")
    if roll in students:
        del students[roll]
        print("student deleted succesully")
    else:
        print("student data not found")
        print(display_students())

def update_name():
    roll = input("Enter Roll Number: ")

    if roll in students:
        new_name = input("Enter New Name: ")
        students[roll]["name"] = new_name
        print("Name updated successfully.")
    else:
        print("Student not found.")


while True:
    print("\n----- STUDENT MANAGEMENT SYSTEM -----")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. update name")
    print("6.exit")

    choice=input("enter the choice ")
    if choice == "1":
        save_students()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        update_name()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")
    
