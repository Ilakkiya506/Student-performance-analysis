students = []

for i in range(3):
    print("\nEnter details for Student", i + 1)

    name = input("Enter student name: ")

    maths = int(input("Enter Maths marks: "))
    physics = int(input("Enter Physics marks: "))
    chemistry = int(input("Enter Chemistry marks: "))
    english = int(input("Enter English marks: "))
    computer = int(input("Enter Computer Science marks: "))

    student = {
        "name": name,
        "Maths": maths,
        "Physics": physics,
        "Chemistry": chemistry,
        "English": english,
        "Computer Science": computer
    }

    students.append(student)

print("\nSTUDENT RECORDS")

for student in students:
    print(student)
