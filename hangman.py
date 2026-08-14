"""
Hangman Game (Python Console)
A simple text-based Hangman game where the player guesses a word one letter at a time.
"""

import random

# Predefined list of exactly 5 words
WORDS = ["python", "challenge", "developer", "program", "terminal"]
MAX_INCORRECT_GUESSES = 6

# ASCII stages for visual progression (0 to 6 incorrect guesses)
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
    """
]


def display_word_progress(secret_word, guessed_letters):
    """Returns the word with guessed letters revealed and unguessed letters as underscores."""
    display = []
    for letter in secret_word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append("_")
    return " ".join(display)


def is_word_complete(secret_word, guessed_letters):
    """Checks if all letters in the secret word have been guessed."""
    for letter in secret_word:
        if letter not in guessed_letters:
            return False
    return True


def play_game():
    """Runs a single session of the Hangman game."""
    # 1. Randomly select one word from the list
    secret_word = random.choice(WORDS)
    
    guessed_letters = []
    incorrect_guesses = 0

    print("\n==========================================")
    print("        WELCOME TO HANGMAN GAME           ")
    print("==========================================")
    print(f"Guess the secret word one letter at a time.")
    print(f"You have a total of {MAX_INCORRECT_GUESSES} incorrect guesses allowed.\n")

    # Game loop using a while loop
    while incorrect_guesses < MAX_INCORRECT_GUESSES and not is_word_complete(secret_word, guessed_letters):
        # Display current Hangman ASCII stage
        print(HANGMAN_STAGES[incorrect_guesses])
        
        # Display current word status (e.g. "_ _ _ _ _")
        print(f"Word: {display_word_progress(secret_word, guessed_letters)}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"Remaining incorrect guesses: {MAX_INCORRECT_GUESSES - incorrect_guesses}")
        
        # Player input
        guess = input("\nEnter a letter: ").strip().lower()

        # Input validation using if-else logic
        if len(guess) != 1 or not guess.isalpha():
            print(">> [Invalid Input] Please enter a single alphabetic letter (a-z).")
        elif guess in guessed_letters:
            print(f">> [Already Guessed] You have already guessed the letter '{guess}'. Try another one.")
        else:
            guessed_letters.append(guess)
            if guess in secret_word:
                print(f">> [Correct!] Great job, '{guess}' is in the word!")
            else:
                incorrect_guesses += 1
                print(f">> [Incorrect!] Sorry, '{guess}' is not in the word.")
        
        print("-" * 42)

    # End of game status
    if is_word_complete(secret_word, guessed_letters):
        print(HANGMAN_STAGES[incorrect_guesses])
        print(f"Word: {display_word_progress(secret_word, guessed_letters)}")
        print("\n******************************************")
        print(f"🎉 CONGRATULATIONS! YOU WON!")
        print(f"The secret word was: {secret_word.upper()}")
        print("******************************************\n")
    else:
        print(HANGMAN_STAGES[incorrect_guesses])
        print("\n******************************************")
        print(f"💀 GAME OVER! You ran out of guesses.")
        print(f"The secret word was: {secret_word.upper()}")
        print("******************************************\n")


def main():
    """Main entry point with replay option."""
    while True:
        play_game()
        play_again = input("Do you want to play again? (y/n): ").strip().lower()
        if play_again != 'y' and play_again != 'yes':
            print("\nThanks for playing Hangman! Goodbye!\n")
            break


if __name__ == "__main__":
    main()