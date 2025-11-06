# Task 1
print("Welcome to SMIT TechFest!")
print("Event organized by Josh Tyler Co of APPDAET BTCS2")

participants = []

num_input = input("How many participants will register?")

if not num_input.isdigit():
    print("\nInvalid input. Please enter a positive number.")
    exit()

num_participants = int(num_input)

if num_participants <= 0:
    print("\nInvalid number of participants.")
    exit()

print("-" * 30)
