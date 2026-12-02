employee_name = input("Enter employee name: ").strip().title()

basic_salary = float(input("Enter basic salary (ETB): "))

transport_allowance = float(input("Enter transport allowance (ETB): "))

food_allowance = float(input("Enter food allowance (ETB): "))

gross_salary = basic_salary + transport_allowance + food_allowance

print("\n" + "=" * 45)

print("             EMPLOYEE PAYSLIP")

print("=" * 45)

print(f"Employee Name: {employee_name}")

print("-" * 45)

print(f"Basic Salary:          {basic_salary:,.2f} ETB")

print(f"Transport Allowance:   {transport_allowance:,.2f} ETB")

print(f"Food Allowance:        {food_allowance:,.2f} ETB")

print("-" * 45)

print(f"Gross Salary:          {gross_salary:,.2f} ETB")

print("=" * 45)

print("          END OF PAYSLIP")

print("=" * 45)
