
exchange_rate = 150

usd_amount = float(input("Enter amount in USD: "))

etb_amount = usd_amount * exchange_rate

print("\n" + "=" * 45)

print("          CURRENCY EXCHANGE DESK")

print("=" * 45)

print(f"USD Amount:       ${usd_amount:,.2f}")

print(f"Exchange Rate:    1 USD = {exchange_rate} ETB")

print("-" * 45)

print(f"ETB Amount:       {etb_amount:,.2f} ETB")

print("=" * 45)

custom_rate = float(input("\nEnter your own exchange rate: "))

custom_etb = usd_amount * custom_rate

print("\nCUSTOM EXCHANGE RESULT")

print("-" * 45)

print(f"USD Amount:       ${usd_amount:,.2f}")

print(f"Custom Rate:      {custom_rate:,.2f}")

print(f"Converted Amount: {custom_etb:,.2f} ETB")

print("=" * 45)
