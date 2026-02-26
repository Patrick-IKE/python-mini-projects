Bot = 3
while Bot == 3:
    print("-" * 30)
    print("Triangle type checker bot")
    print("-" * 30)
    Name = input("what is your name? ").capitalize()
    print(f"Hello {Name}. Welcome to the triangle type checker bot. Enter 3 values below for X, Y, and Z respectively.")
    X = float(input("Enter X: "))
    Y = float(input("Enter Y: "))
    Z = float(input("Enter Z: "))
    if X == Y and X == Z:
        print("This is an Equilateral triangle.")
    elif X != Y and X == Z:
        print("This is an Isosceles triangle.")
    elif X == Y and X != Z:
        print("This is an Isosceles triangle.")
    elif X != Y and Y == Z:
        print("This is an Isosceles triangle.")
    elif X != Y and X != Z:
        print("This is a Scalene triangle.")
    Bot = int(input("press 3 to continue: "))
print(int(input("Invalid entry! End of the program.")))
