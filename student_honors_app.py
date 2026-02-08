# Name: Jatin Kumar
# File Name: student_honors_app.py
# Description: Determines if a student qualifies for Dean's List or Honor Roll.

while True:
    last_name = input("Enter student's last name (or ZZZ to quit): ")

    if last_name.upper() == 'ZZZ':
        print("Exiting student records processing.")
        break

    first_name = input("Enter student's first name: ")

    try:
        gpa = float(input("Enter student's GPA: "))
    except ValueError:
        print("Invalid GPA. Try again.\n")
        continue

    print(f"\nStudent: {first_name} {last_name} | GPA: {gpa}")

    if gpa >= 3.5:
        print("Dean's List")
    elif gpa >= 3.25:
        print("Honor Roll")
    else:
        print("No honors")

    print("-" * 40)
