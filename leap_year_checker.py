year = int(input("Input year: "))
div = year % 4
div1 = year % 100
div2 = year % 400

if (div == 0 and div1 != 0) or div2 == 0:
    print("Leap Year")
else: 
    print("Not Leap Year")
