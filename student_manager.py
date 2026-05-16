students = []

def show_menu():
    print("===== Student Manager =====")
    print("1. Add a new Student")
    print("2. View all Students")
    print("3. Search for a Student")
    print("4. Update Student Information")
    print("5. Delete a Student")
    print("6. Exit")
    print("==========================")

def add_student():

    print("Adding a new Student...")
    name = input("Enter Student Name: ").strip()
    while name == "":
        print("Error: Name cannot be empty. Please enter a valid name.")
        name = input("Enter Student Name: ").strip()

    while True:
        age_str = input("Enter Student Age: ").strip()
        try:
            age = int(age_str)
            if age <= 0:
                print("Error: Age must be a positive integer. Please enter a valid age.")
                
            else:
                break
        except ValueError:
            print("Error: Please enter a valid digit e.g 15, 20, 25.")
        
    grade = input("Enter Student Grade: ").strip()
    while grade == "":
        print("Error: Grade cannot be empty. Please enter a valid grade.")
        grade = input("Enter Student Grade: ").strip()

    student = {"name": name, "age": age, "grade": grade}
    students.append(student)
    print(f"\nStudent '{name}' added successfully!")

def view_students():
    print("\n===== All Students ======")
    if len(students) == 0:
        print("No students found. Please add a student first.")
    else:
        for index, student in enumerate(students, start=1):
            print(f"{index}. Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
            print("  --------------------------")
    input("\nPress Enter to return to the main menu...")

def search_student():
    print("\n===== Search for a Student =====")

    if len(students) == 0:
        print("No students found. Please add a student first.")
        input("\nPress Enter to return to the main menu...")
        return
    search_name = input("Enter name of student to search: ").strip()
    
    for student in students:
        if student["name"].lower() == search_name.lower():
            print(f"\nStudent found: Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
            found = True
            break
    else:
        print(f"No students found with the name '{search_name}'.")
    
    input("\nPress Enter to return to the main menu...")

def update_student():
    print("\n===== Update Student Information =====")

    if len(students) == 0:
        print("No students found. Please add a student first.")
        input("\nPress Enter to return to the main menu...")
        return

    search_name = input("Enter the name of the student to update: ").strip()

    for student in students:
        if student["name"].lower() == search_name.lower():
            print(f"\nStudent found: Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
            print("\nWhat would you like to update?")
            print("1. Name")
            print("2. Age")
            print("3. Grade")

            update_choice = input("\nEnter your choice (1-3): ").strip()

            if update_choice == "1":
                new_name = input("Enter new name: ").strip()
                while new_name == "":
                    print("Error: Name cannot be empty.")
                    new_name = input("Enter new name: ").strip()
                student["name"] = new_name
                print(f"\nName updated successfully to '{new_name}'!")

            elif update_choice == "2":
                while True:
                    new_age = input("Enter new age: ").strip()
                    try:
                        new_age = int(new_age)
                        if new_age <= 0:
                            print("Error: Age must be a positive integer.")
                        else:
                            student["age"] = new_age
                            print(f"\nAge updated successfully to '{new_age}'!")
                            break
                    except ValueError:
                        print("Error: Please enter digits only e.g 15, 20, 25.")

            elif update_choice == "3":
                new_grade = input("Enter new grade: ").strip()
                while new_grade == "":
                    print("Error: Grade cannot be empty.")
                    new_grade = input("Enter new grade: ").strip()
                student["grade"] = new_grade
                print(f"\nGrade updated successfully to '{new_grade}'!")

            else:
                print("Invalid choice. Please enter a number between 1 and 3.")

            input("\nPress Enter to return to the main menu...")
            return

    else:
        print(f"No student named '{search_name}' was found.")
        input("\nPress Enter to return to the main menu...")

def delete_student():
    print("\n===== Delete a Student =====")

    if len(students) == 0:
        print("No students found. Please add a student first.")
        input("\nPress Enter to return to the main menu...")
        return

    search_name = input("Enter the name of the student to delete: ").strip()

    for student in students:
        if student["name"].lower() == search_name.lower():
            print(f"\nStudent found: Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
            
            confirm = input(f"\nAre you sure you want to delete '{student['name']}'? (yes/no): ").strip().lower()
            
            if confirm == "yes":
                students.remove(student)
                print(f"\nStudent '{search_name}' has been deleted successfully!")
            else:
                print(f"\nDeletion cancelled. '{student['name']}' was not deleted.")
            
            input("\nPress Enter to return to the main menu...")
            return
    else:
        print(f"No student named '{search_name}' was found.")
        input("\nPress Enter to return to the main menu...")

def main():
    while True:
        show_menu()
        choice = input("Pick a task (1-6): ").strip()
        
        if choice == "1":
            add_student()       
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting Student Manager...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()

