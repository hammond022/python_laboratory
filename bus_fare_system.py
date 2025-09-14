age = int(input("Input age: "))
dest = int(input("Input destination (Zone 1: ₱20 | Zone 2: ₱30  Zone 3: ₱40): "))
disc = [20, 30, 40]

if age < 5: print("Free ride")
elif age >= 5 and age < 18: print(f"Fare: {disc[dest - 1] - (disc[dest - 1] * 0.50)}") 
elif age > 60: print(f"Fare: {disc[dest - 1] - (disc[dest - 1] * 0.30)}") 
else: print(f"Fare: {disc[dest - 1]}")

