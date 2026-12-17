import random as rnd

from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

MAXIMUM_MISTAKES = len(STAGES) - 1

#Colors
GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
RESET = "\033[0m"

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[rnd.randint(0, len(WORDS) - 1)]

def get_valid_input():
    """Gets a valid input from the user."""
    while True:
        guess = input(f"{CYAN}Guess a letter: {RESET}").strip().lower()
        if len(guess) == 1 and guess.isalpha():
            return guess
        print("Please enter a single letter.")

def display_game_state(mistakes, secret_word, guessed_letters):
    """Display the snowman stage for the current number of mistakes."""
    print(STAGES[mistakes])
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print(f"Word: {display_word}\n")

def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    wrong_guesses = []
    mistakes = 0
    won = False

    print("Welcome to Snowman Meltdown!")

    while mistakes < MAXIMUM_MISTAKES and not won:
        display_game_state(mistakes, secret_word, guessed_letters)
        guess = get_valid_input()
        if guess in secret_word:
            print(f"{GREEN}You guessed: {guess}{RESET}")
            if guess not in guessed_letters:
                guessed_letters.append(guess)
            if all(char in guessed_letters for char in secret_word):
                won = True
        else:
            print(f"{RED}You guessed: {guess}{RESET}")
            mistakes += 1
            wrong_guesses.append(guess)

    display_game_state(mistakes, secret_word, guessed_letters)
    if won:
        print(f"{GREEN}Congratulations, you saved the snowman!{RESET}")
    else:
        print(f"{RED}Sorry, you lost the snowman!{RESET}")
        print(f"the secret word was: {GREEN}{secret_word}{RESET}, you guessed: {RED}{wrong_guesses}{RESET}")