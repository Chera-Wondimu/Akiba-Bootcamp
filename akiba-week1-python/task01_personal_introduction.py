
full_name = input("Enter your full name: ").strip().title()

age = int(input("Enter your age: "))

city = input("Enter your city: ").strip().title()

university = input("Enter your university: ")

department = input("Enter your department: ")

favorite_language = input("Enter your favorite programming language: ").strip().title()

programming_goal = input("Enter your programming goal: ")

print("\n" + "=" * 45)

print("          STUDENT INTRODUCTION")

print("=" * 45)

print(f"\nMy name is {full_name}.")

print(f"I am {age} years old.")

print(f"I live in {city}.")

print(f"I study {department} at {university}.")

print(f"My favorite programming language is {favorite_language}.")

print("\nMy programming goal:")

print(programming_goal)

print("\n" + "=" * 45)
