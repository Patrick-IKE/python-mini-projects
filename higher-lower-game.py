Name = input("what is your name? ").capitalize()
Number1= float(input(f"Hello {Name}. Welcome, enter your first number: "))
Number2 = float(input(f"Hello {Name}. Welcome, enter your second number: "))
Number3 = float(input(f"Hello {Name}. Welcome, enter your third number: "))
Total_Num = [Number1, Number2, Number3]
print("The Highest number is: ", max(Total_Num))
print("The Middle number is: ", Total_Num[1])
print("The Lowest number is: ", min(Total_Num))