#Hangman Game
import random

def hangman():
    # Predefined word list
    words = ["python", "hangman", "computer", "science", "programming"]
    word = random.choice(words)  # Pick random word
    guessed = ["_"] * len(word)  # Store correct guesses
    attempts = 6
    guessed_letters = []

    print("Welcome to Hangman!")
    print("Word to guess: ", " ".join(guessed))

    while attempts > 0 and "_" in guessed:
        guess = input("Guess a letter: ").lower()

        # Check valid input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess!")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

        print("Word: ", " ".join(guessed))
        print("Guessed letters: ", ", ".join(guessed_letters))

    if "_" not in guessed:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("😢 Out of attempts! The word was:", word)


# Run the game
hangman()