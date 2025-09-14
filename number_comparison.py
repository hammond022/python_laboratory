numbers = ["first", "second", "third"]
largest = 0
for index, item in enumerate(numbers):
    numbers[index] = int(input(f"Input {numbers[index]} number:"))
    print(f"this {numbers[index]}")
if numbers[0] > numbers[1]:
    largest = numbers[0]
if numbers[2] > largest:
    largest = numbers[2]
print(f"Largest number: {largest}")
odd = True if largest % 2 == 0 else False
if odd: print("even")
else: print("odd")
