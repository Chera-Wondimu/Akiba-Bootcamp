student_name = input("Enter student name: ").strip().title()

student_id = input("Enter student ID: ").strip()

department = input("Enter department: ").strip().title()

year = int(input("Enter academic year: "))

university = input("Enter university: ").strip()

phone_number = input("Enter phone number: ").strip()

print("\n" + "+" + "-" * 38 + "+")

print("|" + "AKIBA STUDENT CARD".center(38) + "|")

print("+" + "-" * 38 + "+")

print("| " + f"Name: {student_name}".ljust(38) + "|")

print("| " + f"ID: {student_id}".ljust(38) + "|")

print("| " + f"Department: {department}".ljust(38) + "|")

print("| " + f"Year: {year}".ljust(38) + "|")

print("| " + f"University: {university}".ljust(38) + "|")

print("| " + f"Phone: {phone_number}".ljust(38) + "|")

print("+" + "-" * 40 + "+")
