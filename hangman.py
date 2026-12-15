import random

# List of predefined words
words = ["python", "computer", "programming", "developer", "keyboard"]

# Randomly select a word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Game loop
while True:
    guess = input("\nGuess a letter: ").lower()

    # Check if the letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Display correctly guessed letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("Word:", " ".join(display_word))

    # Check if the player has won
    if "_" not in display_word:
        print("Congratulations! You guessed the word!")
        break
