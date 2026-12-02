student_name = input("Enter student name: ").strip().title()

python_score = float(input("Enter Python score: "))

english_score = float(input("Enter English score: "))

mathematics_score = float(input("Enter Mathematics score: "))

average = (python_score + english_score + mathematics_score) / 3

print("\n" + "=" * 45)

print("             EXAM RESULT REPORT")

print("=" * 45)

print(f"Student Name: {student_name}")

print("-" * 45)

print(f"Python Score:       {python_score:.2f}")

print(f"English Score:      {english_score:.2f}")

print(f"Mathematics Score:  {mathematics_score:.2f}")


print(f"Average Score:      {average:.2f}")

print("=" * 45)
