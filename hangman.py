import random

words = ["python", "hangman", "computer", "student", "hardwork", "college"]
word = random.choice(words)
guessed = []
wrong = 0
max_wrong = 6

print("Welcome to Hangman!")

while wrong < max_wrong:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong guesses left:", max_wrong - wrong)

    if "_" not in display:
        print("You won! The word was:", word)
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
    elif guess in guessed:
        print("Already guessed!")
    elif guess in word:
        guessed.append(guess)
        print("Correct!")
    else:
        guessed.append(guess)
        wrong += 1
        print("Wrong!")
else:
    print("\nYou lost! The word was:", word)