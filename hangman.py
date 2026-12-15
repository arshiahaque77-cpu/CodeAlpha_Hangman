import random

words = ["python", "computer", "programming", "developer", "keyboard"]

secret_word = random.choice(words)

guessed_letters = []

display_word = ""

for letter in secret_word:
    if letter in guessed_letters:
        display_word += letter
    else:
        display_word += "_"

print("Word:", " ".join(display_word))

print(secret_word)