import sys
def test_code():
    retry = input("Press 1 to continue or 0 to exit the program: ")
    while retry not in ["1", "0"]:
        print("Invalid input!")
        retry = input("Press 1 to continue or 0 to exit the program: ")
    if retry == "0":
        print("End of the program, bye!")
        sys.exit()

import random

while True:
    print("-" * 45)
    random_num = random.randint(1, 20)

    name = input("what is your name? ").title()
    print(f"Hello {name}. Welcome, guess a number between 1 and 100. You have 3 trials below:")
    pick_1 = int(input("Enter your first guess: "))
    pick_2 = int(input("Enter your second guess: "))
    pick_3 = int(input("Enter your third guess: "))
    t_picks = [pick_1, pick_2, pick_3]
    print(t_picks)
    correct_match = random_num
    if correct_match in t_picks:
        print(f"Number {correct_match} was a Match.")
    else:
        print("No Matches")
    print("-" * 45)
    test_code()
