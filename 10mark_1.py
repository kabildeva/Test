students = []   

def add_student():
    name = input("Enter the Student Name: ")
    roll = int(input("Enter the Roll Number: "))
    tamil = int(input("Enter the Tamil mark: "))
    english = int(input("Enter the English mark: "))

    student = {
        "name": name,
        "roll": roll,
        "tamil": tamil,
        "english": english
    }
    students.append(student)
    print("Student added successfully!\n")

def view_all_students():
    if not students:
        print("No students found.\n")
        return

    for s in students:
        print("Name:", s["name"])
        print("Roll Number:", s["roll"])
        print("Tamil:", s["tamil"])
        print("English:", s["english"])
        print("-" * 20)

def search_student():
    roll = int(input("Enter roll number to search: "))

    for s in students:
        if s["roll"] == roll:
            print("Name:", s["name"])
            print("Roll Number:", s["roll"])
            print("Tamil:", s["tamil"])
            print("English:", s["english"])
            return
    print("Student not found!\n")

def update_marks():
    roll = int(input("Enter roll number to update marks: "))

    for s in students:
        if s["roll"] == roll:
            print("Current Tamil:", s["tamil"])
            print("Current English:", s["english"])
            s["tamil"] = int(input("Enter new Tamil mark: "))
            s["english"] = int(input("Enter new English mark: "))
            print("Marks updated!\n")
            return
    print("Student not found!\n")

def delete_student():
    roll = int(input("Enter roll number to delete: "))

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted!\n")
            return
    print("Student not found!\n")

def class_average():
    if not students:
        print("No students available.\n")
        return

    total = sum(s["tamil"] + s["english"]for s in students)   
    avg = total / (2 * len(students))
    print("Class Average:", avg, "\n")

def top_performers():
    if not students:
        print("No students available.\n")
        return

    students_sorted = sorted(students, key=lambda s: s["tamil"] + s["english"])
    print("Top Performer:")
    top = students_sorted[0]
    print("Name:", top["name"])
    print("Roll:", top["roll"])
    print("Total:", top["tamil"] + top["english"])
    print()

def main():
    while True:
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Class Average")
        print("7. Top Performers")
        print("8. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1: add_student()
        elif choice == 2: view_all_students()
        elif choice == 3: search_student()
        elif choice == 4: update_marks()
        elif choice == 5: delete_student()
        elif choice == 6: class_average()
        elif choice == 7: top_performers()
        elif choice == 8:
            print("Exiting program...")
            break
        else:
            print("Invalid choice!\n")

if __name__ == "__main__":
    main()
