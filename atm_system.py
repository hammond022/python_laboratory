amount = int(input("Input withdrawal amount: "))
mult = amount % 100
if mult == 0: print("Transaction Successful")
else: print("Invalid amount")