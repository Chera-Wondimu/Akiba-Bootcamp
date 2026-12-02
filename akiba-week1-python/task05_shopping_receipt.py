customer_name = input("Enter customer name: ").strip().title()

product_name = input("Enter product name: ").strip().title()

price = float(input("Enter product price (ETB): "))

quantity = int(input("Enter quantity: "))

total = price * quantity

print("\n" + "=" * 40)

print("        ETHIOPIAN SHOPPING RECEIPT")

print("=" * 40)

print(f"Customer: {customer_name}")

print(f"Product: {product_name}")

print(f"Unit Price: {price:,.2f} ETB")

print(f"Quantity: {quantity}")

print("-" * 40)

print(f"TOTAL: {total:,.2f} ETB")

print("=" * 40)

print("       Thank you for shopping!")

print("=" * 40)
