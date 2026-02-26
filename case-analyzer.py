Problem = 5
while Problem ==5:
    Name = input("What is your name? ")
    Name = Name.capitalize()
    Sentence = input(f"Hello {Name}, welcome, enter your sentence: ")
    Upper_case_letter_count = 0
    Lower_case_letter_count = 0
    for letter in Sentence:
        if letter.isupper():
            Upper_case_letter_count += 1
        elif letter.islower():
            Lower_case_letter_count += 1

    print("Number of uppercase letters is:", Upper_case_letter_count)
    print("Number of lowercase letters is:", Lower_case_letter_count)

    Problem = int(input("press 5 to continue: "))
print("End of program.")