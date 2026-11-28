import random

WORDS = [
    "python",
    "hangman",
    "program",
    "computer",
    "keyboard",
    "portfolio",
]

# One stage for the start, then one for each incorrect guess.
HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """,
]


def display_game(secret_word, guessed_letters, mistakes):
    """Show the gallows, word progress, and letters already guessed."""
    print(HANGMAN_STAGES[mistakes])

    masked_word = " ".join(
        letter.upper() if letter in guessed_letters else "_"
        for letter in secret_word
    )
    print("Word:   ", masked_word)

    if guessed_letters:
        print("Guessed:", " ".join(sorted(letter.upper() for letter in guessed_letters)))
    else:
        print("Guessed: (none)")

    print(f"Incorrect guesses left: {6 - mistakes}")


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    mistakes = 0

    print("Welcome to Hangman!")
    print("Guess the hidden word one letter at a time.")

    while mistakes < 6:
        display_game(secret_word, guessed_letters, mistakes)

        # If every letter in the word has been guessed, the player wins.
        if all(letter in guessed_letters for letter in secret_word):
            print("\nYou win! The word was:", secret_word.upper())
            return

        guess = input("\nEnter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter from A to Z.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess.upper()}'. Try another letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Good guess!")
        else:
            mistakes += 1
            print("That letter is not in the word.")

    # Show the final gallows and reveal the word after six mistakes.
    display_game(secret_word, guessed_letters, mistakes)
    print("\nGame over. The word was:", secret_word.upper())


if __name__ == "__main__":
    play_game()