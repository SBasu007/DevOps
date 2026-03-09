grades = {"Student1": 85, "Student2": 92, "Student3": 78, "Student4": 90}
choice = int(input("Enter 1 to display all student grades, or 2 to update an existing student's grade, or 3 to add a new student: "))
if choice == 1:
    for student, grade in grades.items():
        print(f"{student}: {grade}")
elif choice == 2:
    student_name = input("Enter the student's name: ")
    if student_name in grades:
        new_grade = int(input("Enter the new grade: "))
        grades[student_name] = new_grade
        print("Grade updated successfully.")
        for student, grade in grades.items():
            print(f"{student}: {grade}")
    else:
        print("Student not found.")
elif choice == 3:
    student_name = input("Enter the student's name: ")
    grade = int(input("Enter the grade: "))
    grades[student_name] = grade
    print("Student added successfully.")
    for student, grade in grades.items():
        print(f"{student}: {grade}")
else:
    print("Invalid choice.")