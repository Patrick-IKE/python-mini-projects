Rerun = 3
while Rerun == 3:
    Username = input("what is your name? ")
    Username = Username.capitalize()
    Sentence = input(f"Hello {Username}. Welcome, enter your sentence: ")
    Vowels_count = 0
    Consonants_count = 0
    Different = "aAeEiIoOuU"
    for letter in Sentence:
        if letter.isalpha():
            if letter in Different:
                Vowels_count += 1
            else:
                Consonants_count += 1
    print("Number of vowels is: ", Vowels_count)
    print("Number of consonants is: ", Consonants_count)
    Rerun = int(input("press 3 to continue: "))
print("End of the program.")