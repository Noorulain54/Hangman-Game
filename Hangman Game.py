import random

# List of predefined words
words = ["python", "flask", "hangman", "computer", "programming"]

# Randomly choose a word
secret_word = random.choice(words)
guessed_letters = []
attempts = 6

print("Welcome to Hangman Game!")
print("Guess the word, one letter at a time.")
print(f"You have {attempts} incorrect guesses allowed.\n")

# Create a display version of the word (e.g., "_ _ _ _")
display_word = ["_"] * len(secret_word)

while attempts > 0 and "_" in display_word:
    print("Word:", " ".join(display_word))
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!\n")
        for i, letter in enumerate(secret_word):
            if letter == guess:
                display_word[i] = guess
    else:
        attempts -= 1
        print(f"Wrong guess! Attempts left: {attempts}\n")

# Final result
if "_" not in display_word:
    print(f"Congratulations! You guessed the word: {secret_word}")
else:
    print(f"Game Over! The word was: {secret_word}")
