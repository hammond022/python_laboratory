studId = input("Enter student ID: ")
name = input("Enter Full name: ")
grades = ["1st", "2nd", "3rd"]
for index, item in enumerate(grades):
    grades[index] = float(input(f"Enter {item} grade: "))
grades.insert(3,((grades[0] + grades[1] + grades[2]) / 3))
sec = input("Enter section: ")

#prints
print("Student Report:")
print(f"ID: {studId}")
print(f"Name: {name}")
print(f"Section: {sec}")
print(f"Grades {grades[0]:.2f}, {grades[1]:.2f}, {grades[2]:.2f}")
print(f"Average: {grades[3]:.2f}")
