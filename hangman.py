import random

# List of words
words = ["apple", "table", "tiger", "robot", "pizza"]

# Choose a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
chances = 6

print("===== HANGMAN GAME =====")

while chances > 0:
    display_word = ""
    word_guessed = True

    # Display the word with guessed letters
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
            word_guessed = False

    print("\nWord:", display_word)

    # Check if the player has guessed the whole word
    if word_guessed:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    # Get user's guess
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("✅ Correct!")
    else:
        chances -= 1
        print("❌ Wrong!")
        print("Remaining chances:", chances)

# If chances become 0
if chances == 0:
    print("\n💀 Game Over!")
    print("The correct word was:", word)