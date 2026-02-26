Rodeo = 7
while Rodeo == 7:
    Name = input("what is your name? ").capitalize()
    Request = input(f"Hello {Name}, welcome, enter any month: ").capitalize()
    Months = {"January": "first",
              "February": "second",
              "March": "third",
              "April": "fourth",
              "May": "fifth",
              "June": "sixth",
              "July": "seventh",
              "August": "eight",
              "September": "ninth",
              "October": "tenth",
              "November": "eleventh",
              "December": "twelfth" }

    if Request in Months:
        print(f"{Request} is the {Months[Request]} month of the year.")
    else:
        print(f"{Request} is not a valid month.")
    Rodeo = int(input("Press 7 to continue: "))
print("End of the program.")