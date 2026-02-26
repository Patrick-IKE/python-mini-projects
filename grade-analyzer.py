Grade_Checker = 1
while Grade_Checker == 1:
    Name = input("What is your name?")
    Name = Name.capitalize()
    Score = float(input(f"Hello {Name}, welcome, enter your score: "))
    if Score >= 90 and Score <= 100:
        print("Your grade is A.")
    elif Score >= 80 and Score <= 89:
        print("Your grade is B.")
    elif Score >= 70 and Score <= 79:
        print("Your grade is C.")
    elif Score >= 60 and Score <= 69:
        print("Your grade is D.")
    elif Score <= 60:
        print("Your grade is F.")
    else:
        print("Invalid grade.")

    Grade_Checker = int(input("press 1 to continue: "))

print("End of the program.")
