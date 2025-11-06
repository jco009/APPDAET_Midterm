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

#Task 4
seen_names = set()
reported_duplicates = set()
duplicate_found = False
for p in participants:
    name = p['name']
    if name in seen_names:
        if name not in reported_duplicates:
            print(f"\nDuplicate name found: {name}")
            reported_duplicates.add(name)
            reported_duplicates = True
    seen_names.add(name)

if not duplicate_found:
    print("\nNo duplicate names.")

#Task 5
track_summary = {}

for p in participants:
    track = p['track']
    track_summary[track] = track_summary.get(track, 0) + 1

print("\nParticipants per track: ")
for track, count in track_summary.items():
    print(f"{track}: {count}")

print("\n--- Registration Complete ---")
