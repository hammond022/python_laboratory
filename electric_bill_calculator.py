consumption = int(input("Input kWH consumed: "))
ph = 0
if consumption <= 100: ph = 5 
else: ph = 8

print(f"Total bill: {(consumption * ph) + 50}")