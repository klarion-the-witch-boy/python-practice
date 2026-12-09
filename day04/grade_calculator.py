
score = int(input("What is your score? "))
if score > 100 or score < 0:
    print("invalid.")
elif score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Keep practicing.")