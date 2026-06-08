# Making a car game:
command = ""
started = False
while True:
    command = input("> ").lower()
    if command == "start":
        if started:
            print("CAR IS ALREADY STARTED!")
        else:
            started = True
            print("car started...")
    elif command == "stop":
        if not started:
            print("car is already stopped.")
        else:
            started = False
            print("car stopped.")
    elif command == "help":
        print("""
    start — to start the car
    stop — to stop the car
    quit — to quit
        """)
    elif command == "quit":
        break
    else:
        print("I don't understand that...")
# Making For Loops:
for item in range(10, 40, 10):
    print(item)
# Calculating prices:
prices = [10, 20, 30]

total = 0
for price in prices:
    total += price
print(f"Total: {total}")