name = input("Enter employee name: ")
salary = float(input("Enter salary: "))
ot = int(input("Enter number of overtime hours: "))
salary = salary + (ot * 150)
tax = salary * 0.12
net = salary - tax
print(f"Gross Salary: {salary:.2f}")
print(f"12% Tax: {tax:.2f}")
print(f"Net Salary: {net:.2f}")