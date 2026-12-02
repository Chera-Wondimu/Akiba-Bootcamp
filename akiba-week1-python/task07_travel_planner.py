destination = input("Enter your destination: ").strip().title()

distance = float(input("Enter distance in kilometers: "))

average_speed = float(input("Enter average speed in km/h: "))

travel_time = distance / average_speed

hours = int(travel_time)

minutes = round((travel_time - hours) * 60)

if minutes == 60:
    hours += 1
    minutes = 0

print("\n" + "=" * 45)

print("             TRAVEL PLANNER")

print("=" * 45)

print(f"Destination: {destination}")

print(f"Distance: {distance:g} km")

print(f"Average Speed: {average_speed:g} km/h")

print(f"Estimated Travel Time: {travel_time:.2f} hours")

print(f"Travel Duration: {hours} hours and {minutes} minutes")

print("=" * 45)
