
celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9 / 5) + 32

print("\n" + "=" * 40)

print("        TEMPERATURE STATION")

print("=" * 40)

print(f"Celsius: {celsius:g} °C")

print(f"Fahrenheit: {fahrenheit:.2f} °F")

fahrenheit_input = float(input("\nEnter temperature in Fahrenheit: "))

celsius_result = (fahrenheit_input - 32) * 5 / 9

print(f"\n{fahrenheit_input:g} °F = {celsius_result:.2f} °C")

print("=" * 40)
