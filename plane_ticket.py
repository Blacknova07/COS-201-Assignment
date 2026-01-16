import random
from datetime import datetime, timedelta

# Destination → Travel time (hours)
travel_times= {
    'London': 6,
    'Paris': 7,
    'New York': 14,
    'Tokyo': 24,
    'Sydney': 22
}

# Destination → Base price (dollars)
base_prices= {
    'Paris': 300,
    'London': 400,
    'Tokyo': 450,
    'New York': 600,
    'Sydney': 700
}
# Weather restrictions
bad_weather= ['storm','heavy rain','flooding','fog']

no_fly_dates= {
    'London': ['2025-12-24', '2025-12-25'],
    'New York': ['2025-11-28', '2025-11-29'],
    'Tokyo': ['2025-10-01', '2025-10-02'],
    'Sydney': ['2025-09-15', '2025-09-16'],
    'Paris': ['2025-08-10', '2025-08-11']
}

# Total rows
TOTAL_ROWS = 150

# Generate all seats (row 1–150, seat 1–6)
available_seats = [(row, seat) for row in range(1, TOTAL_ROWS + 1) for seat in range(1, 7)]

print("=== PLANE TICKET ISSUER ===")
# Passenger details
name= input('Enter passenger name:').capitalize()
age= int(input('Enter passenger age:'))

#age restriction check
if age < 15:
    print('Passenger is under 15 years old.')
    guardian_age= int(input("Enter accompanying adult's age (must be 18+): "))
    if guardian_age < 18:
        print('***cannot issue ticket: Guardian must be 18 or older***')
        exit()
    else:
        print('Guardian confirmed. proceeding with ticket issuance.')

#pet acceptance
pet= input('Are you traveling with a pet? (yes/no): ').lower()
if pet == 'yes':
    pet_vaccination= input('is your pet vaccinated? (yes/no):').lower()
    if pet_vaccination == 'yes':
        print('Pet vaccination confirmed. proceeding with ticket issuance.')
    else:
        print('\n***cannot issue ticket: All pets must be vaccinated***')
        exit()
else:
    print('No pets declared. proceeding with ticket issuance.')

# Destination
destination = input("Enter destination: ").capitalize()

# Validate destination
if destination not in travel_times:
    print("*** LOCATION NOT LISTED ***")
    exit()

# ask user to pick class
print('\nAvailable Classes:')
print("1. First Class (+$400)")
print("2. Business Class (+$350)")
print("3. Economy Class (base price)")

class_choice = input("Enter your class choice (first/business/economy): ").lower()
if class_choice == "first":
    travel_class = "First Class"
    class_surcharge = 600
    # Assign row in 1-25
    row = random.randint(1, 25)
elif class_choice == "business":
    travel_class = "Business Class"
    class_surcharge = 350
    # Assign row in 26-40
    row = random.randint(26, 40)
elif class_choice == "economy":
    travel_class = "Economy Class"
    class_surcharge = 0
    # Assign row in 41-150
    row = random.randint(41, 150)
else:
    print("\n*** Invalid class choice ***")
    exit()


# Assign seat (1-6)
seat = random.randint(1, 6)
if (row, seat) in available_seats:
    available_seats.remove((row, seat))
else:
    # fallback if seat already taken
    seat = random.choice([s for r, s in available_seats if r == row])
    available_seats.remove((row, seat))

# Show price
base_price = base_prices[destination]
final_price = base_prices[destination] + class_surcharge
print(f"\nThe price for {travel_class} to {destination.title()} is: ${final_price}")

#get travel date
travel_date_input = input("Enter travel date (YYYY-MM-DD): ")
travel_date = datetime.strptime(travel_date_input, "%Y-%m-%d").date()
# Check no-fly dates
if travel_date_input in no_fly_dates.get(destination, []):
    print(f"\n*** Cannot issue ticket: No flights to {destination} on {travel_date_input} ***")
    exit()
else:
    print("Travel date confirmed. Proceeding with ticket issuance.")

# check weather conditions
weather_condition = input(f"Enter weather prediction for Lagos on {travel_date_input} (e.g., clear, storm, heavy rain): ").lower()
if weather_condition in bad_weather:
    print(f"\n*** Cannot issue ticket: Flights to {destination} are suspended due to {weather_condition} ***")
    exit()
else:
    print("Weather conditions are clear. Proceeding with ticket issuance.")

# Confirm booking
confirm = input("Do you want to book this ticket? (yes/no): ").lower()
if confirm != "yes":
    print("Booking cancelled.")
    exit()

# Get departure time
departure_input = input("Enter departure time (HH:MM, 24-hour format): ")
departure_time = datetime.strptime(departure_input, "%H:%M")

# Calculate arrival time
duration_hours = travel_times[destination]
arrival_time = departure_time + timedelta(hours=duration_hours)




# Print Ticket
print("\n====================================")
print("              PLANE TICKET")
print("====================================")
print(f"Passenger Name : {name}")
print(f"Age            : {age}")
print(f"Destination    : {destination.title()}")
print(f"Class          : {travel_class}")
print(f"Row & Seat     : Row {row}, Seat {seat}")
print(f"Ticket Price   : ${final_price}")
print("------------------------------------")
print(f"Departure Time : {departure_time.strftime('%H:%M')}")
print(f"Arrival Time   : {arrival_time.strftime('%H:%M')}")
print(f"Duration       : {duration_hours} hours")
print("====================================")
print("     WISHING YOU A SAFE JOURNEY!")
print("====================================")
