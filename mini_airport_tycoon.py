import random
import time 

balance = 10000
day = 1

flights = []
gates = ["A1","A2","A3","A4"]
available_gates = gates.copy() 

def print_line():
    print("-"*50)

def show_status():
    print_line()
    print(f"Day{day} | Balance: ${balance}")
    print(f"Gates Available: {','.join(available_gates) if available_gates else 'None'}")
    print(f"Flights Active:{len(flights)}")
    print_line()

def add_flight():
    global balance 
    if not available_gates:
        print("No gates available! Delay or complete flights first.")
        return 

    flight_no = "SG" + str(random.randint(0,999))
    destination = random.choice(["Singapore (SIN)","Kuala Lumpur (KUL)","Tokyo Haneda (HND)","Seoul Incheon (ICN)","Shanghai Pudong (PVG)"])
    gate = available_gates.pop(0)
    status = "scheduled"
    flights.append({"flights_no":flight_no,"destination":destination,"gate":gate,"status":status})
    print(f"Added flight {flight_no} to {destination} at Gate {gate}.")


def delay_flight():
    global balance
    if not flights:
        print("No flights to delay.")
        return

    flight = random.choice(flights)
    flight["status"] = "delayed"
    balance_change(-500)
    print(f"Flight {flight['flight_no']} delayed! $500 has been deducted from your balance.")

def complete_flight():
    global balance 
    if not flights:
        print("No active flights to complete.")
    return

    flight = flights.pop(0)
    available_gates.append(flight["gate"])
    if flight["status"] == "delayed":
        balance_change(-500)
        print(f"Flight {flight['flight_no']} departed late. $500 has been deducted from your balance.")
    else:
        balance_change(+1000)
        print(f"Flight {flight['flight_no']} departed on time! $1000 has been credited to your balance!")
    
def random_event():
    """Occasional random good/bad events"""
    global balance 
    event_chance = random.randint(1,5)
    if event_chance == 1:
        change = random.choice([-1000,+1000])
        if change > 0:
            print("VIP Charter landed successfully! You have earned $1000.")
        else:
            print("Unexpected runway repair at the airport. $1000 has been deducted from your balance.")
        balance_change(change)

def balance_change(amount):
    global balance
    balance += amount 
    if balance < 0:
        balance = 0

print("Welcome to Mini Airport Tycoon!")
print("Manage your flights, gates, and budget wisely!.\n")

while True:
    show_status()
    print("1. Add New Flight")
    print("2. Delay a random flight")
    print("3. Complete a flight (depart)")
    print("4. End day")
    print("0. Quit Game")
    choice = input("Choose an action: ").strip()

    if choice == "1":
        add_flight()
    elif choice == "2":
        delay_flight()
    elif choice == "3":
        complete_flight()
    elif choice == "4":
        print("\nEnding day...")
        time.sleep(1)
        random_event()
        day += 1
    elif choice == "0":
        print("Thanks for playing Mini Airport Tycoon!")
        break
    else:
        print("Invalid option, please try again!")

    if balance >= 20000:
        print("\n Congratulations! Your airport is thriving! You win!")
        break
    elif balance <= 0:
        print("\n Your airport went bankrupt! Game over!")
        break

    