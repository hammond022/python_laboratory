ave = float(input("Input average grade: "))
income = float(input("Input family income: "))

if ave >= 90 and income < 200000: print("Full Scholarship")
elif ave >= 85 and income < 500000: print("Partial Scholarship")
else: print("Not Eligible")
