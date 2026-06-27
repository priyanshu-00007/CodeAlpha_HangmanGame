import random

# Predefined words
words = ["apple", "java", "tiger", "house", "chair"]

# Select a random word
word = random.choice(words)

# Create a list of underscores
guessed = ["_"] * len(word)

wrong_guesses = 0
max_wrong = 6

print("===== Hangman Game =====")

while wrong_guesses < max_wrong:

    print("\nWord:", " ".join(guessed))
    letter = input("Enter a letter: ").lower()

    found = False

    # Check if the letter exists in the word
    for i in range(len(word)):
        if word[i] == letter:
            guessed[i] = letter
            found = True

    if found:
        print("Correct!")
    else:
        wrong_guesses += 1
        print("Wrong!")
        print("Remaining chances:", max_wrong - wrong_guesses)

    # Check if the word is fully guessed
    if "_" not in guessed:
        print("\nCongratulations!")
        print("You guessed the word:", word)
        break

else:
    print("\nGame Over!")
    print("The correct word was:", word)