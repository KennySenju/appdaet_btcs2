subject1Grade = int(input("Enter grade for subject 1: "))
subject2Grade = int(input("Enter grade for subject 2: "))
subject3Grade = int(input("Enter grade for subject 3: "))
subject4Grade = int(input("Enter grade for subject 4: "))
subject5Grade = int(input("Enter grade for subject 5: "))

average = (subject1Grade + subject2Grade + subject3Grade + subject4Grade + subject5Grade) / 5

print(f"Your average is {average}")

if average >= 90:
    print("Well done!")
    print("You are eligible for Latin Honors!")
elif average >= 70:
    print("You passed!")
    print("Congratulations!")
else:
    print("You failed!")


