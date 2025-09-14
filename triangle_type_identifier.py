triangle = ["first", "second" ,"third"]

for index, item in enumerate(triangle):
    triangle[index] = input(f"Input {triangle[index]} side: ")

if triangle[0] == triangle [1] and triangle[0] == triangle [2]:
    print("Equilateral")
elif (triangle[0] + triangle[1]) <= triangle[2]:
    print("Not a valid traingle")
elif triangle[0] == triangle[1] or triangle[0] == triangle[2]:
    print("Isoceles")
elif triangle[0] != triangle[1] and triangle[0] != triangle[2]:
    print("Scalene")