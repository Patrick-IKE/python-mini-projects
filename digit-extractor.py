Name = input("what is your name? ").capitalize()
feed = input(f"Hello {Name}. Welcome, enter random numbers here: ")
reed = feed.split(",")
ALL = []
for numbs in reed:
    if numbs.strip() != "":
        ALL.append(int(numbs))

ALL = [1,17,3,5,8,16,23,39,40,51]
Total_sum = 0
for digit in ALL:
    Total_sum += digit

Odd_numbers = []
Even_numbers = []
for digit in ALL:
    if digit % 2 != 0:
        Odd_numbers.append(digit)
    else:
        Even_numbers.append(digit)


score_odd = 0
for number in Odd_numbers:
    score_odd += number

score_even = 0
for number in Even_numbers:
    score_even = score_even + number

print(f"(1.) The sum of the array is {Total_sum}.")
print("-" * 33)
print(f"(2.) The sum of all the odd numbers is {score_odd}.")
print(f"(3.) The sum of all the even numbers is {score_even}.")