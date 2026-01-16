# Naira to Dollar Converter

# Step 1: Enter amount in Naira
#naira = float(input("Enter amount in Naira (₦): "))

# Step 2: Enter exchange rate (₦ per $1)
#rate = float(input("Enter the exchange rate (₦ per $1): "))

# Step 3: Convert
#dollars = naira / rate

# Step 4: Display result
#print(f"{naira} Naira is equal to ${dollars:.2f}")



# Supported currencies
currencies = ["NGN" , "EUR" , "CAD" , "GHS" , "JPY"]

# Step 1: choose currency
currency = input("Enter currency (NGN , EUR, CAD, GHS , JPY): ").strip().upper()

if currency not in currencies:
    print("Invalid currency. Please choose from NGN , EUR, CAD, GHS.")
else:
    print(f"You selected: {currency}")

    # Step 2: Confirm
    confirm = input("yes/no: ").strip().lower()
    if confirm in ("yes", "y"):
        
        # Step 3: Ask for amount
        amount = float(input(f"Enter amount in {currency}: "))
        rate = float(input(f"Enter exchange rate ({currency} per $1): "))
        
        # Step 4: Convert to dollars
        dollars = amount / rate
        print(f"{amount} {currency} is equal to ${dollars:.2f}")
    
    else:
        print("Cancelled. Please run the program again to pick a currency.")

