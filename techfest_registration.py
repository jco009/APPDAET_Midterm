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

#Task 2
for i in range(num_participants):
    print(f"\nRegistering participant #{i+1}")
    name = input("Enter participant name: ")
    track = input("Enter chosen track: ")

    record = {
        "name": name,
        "track": track,
    }
    participants.append(record)

print("\n" + "-" * 30)
print("Registered participants:")
for i, p in enumerate(participants):
    print(f"{i+1}. {p['name']} - {p['track']}")
print("+" * 30)

#Task 3
unique_tracks = {p['track'] for p in participants}

print("\nTracks offered in this event.")
print(", ".join(unique_tracks))

if len(participants) < 2:
    print("Not enough variety in tracks.")