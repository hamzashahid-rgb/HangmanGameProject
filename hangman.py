import random

def hangman():
    words = ["python", "hangman", "computer", "program", "game"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = []

    print("Welcome to Hangman")
    print("Guess the word: ", " ".join(guessed))

    while attempts > 0 and "_" in guessed:
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter: ")
            continue

        if guess in used_letters:
            print("You already guess that letter!")
            continue

        used_letters.append(guess)

        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
            print("Correct: ", " ".join(guessed))

        else:
            attempts -= 1
            print(f"Wrong! You have {attempts} attempts left.")

    if "_" not in guessed:
        print("Congratulations! You guessed the word", word)

    else:
        print("Game Over! The word was", word)

hangman()