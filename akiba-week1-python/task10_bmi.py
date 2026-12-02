person_name = input("Enter your name: ").strip().title()

weight = float(input("Enter your weight in kilograms: "))

height = float(input("Enter your height in meters: "))

bmi = weight / (height ** 2)

print("\n" + "=" * 45)

print("              BMI CALCULATOR")

print("=" * 45)

print(f"Name: {person_name}")

print(f"Weight: {weight:g} kg")

print(f"Height: {height:g} m")

print("-" * 45)

print(f"Your BMI: {bmi:.2f}")

print("=" * 45)

print("       BMI CALCULATION COMPLETED")

print("=" * 45)
