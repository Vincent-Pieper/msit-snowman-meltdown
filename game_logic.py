import os
import random

from ascii_art import STAGES


WORDS = ["python", "git", "github", "snowman", "meltdown"]


def display_game_state(
    mistakes: int,
    secret_word: str,
    guessed_letters: list,
) -> None:
    print(STAGES[mistakes])

    game_state_prefix = "Word: "
    game_state = ""

    for letter in secret_word:
        if letter in guessed_letters:
            game_state = game_state + letter
            continue

        game_state = game_state + "_"

    formatted_game_state = format_game_state(game_state)
    print(game_state)


def format_game_state(game_state: str) -> str:
    game_state_list = list(game_state)
    return " ".join(game_state_list)


def update_lives(lives: int, success: bool) -> int:
    if not success:
        lives -= 1

    return lives


def get_input_success(guess: str, secret_word: str) -> bool:
    if guess in secret_word:
        return True

    return False


def update_guessed_letters(
    guess: str,
    guessed_letters: list[str],
) -> list[str]:
    if guess not in guessed_letters:
        guessed_letters.append(guess)

    return guessed_letters


def update_mistakes(mistakes: int, success: bool) -> int:
    if success:
        return mistakes

    mistakes += 1
    return mistakes


def check_game_won(
    secret_word: str,
    guessed_letters: list[str],
) -> bool:
    for letter in secret_word:
        if letter not in guessed_letters:
            return False

    return True


def get_final_message(
    lives: int,
    mistakes: int,
    secret_word: str,
    guessed_letters: list,
) -> None:
    print()

    if lives == 0:
        print()
        print("     G")
        print("     A")
        print("     M")
        print("   OVER")
    else:
        print("CONGRATULATIONS - YOU SAVED THE SNOWMAN")

    print()
    display_game_state(
        mistakes,
        secret_word,
        guessed_letters,
    )


def check_repetitive_input(
    guess: str,
    guessed_letters: list[str],
) -> bool:
    if guess in guessed_letters:
        print("You already tried that letter, try again!")
        return True

    return False


def get_user_guess(guessed_letters: list[str]) -> str:
    valid_input = False
    repeated_input = True

    while not valid_input or repeated_input:
        guess = input("Guess a letter: ").lower().strip()
        valid_input = check_valid_input(guess)

        if not valid_input:
            continue

        repeated_input = check_repetitive_input(
            guess,
            guessed_letters,
        )

    return guess


def check_valid_input(guess) -> bool:
    if len(guess) == 1 and guess.isalpha():
        return True

    print("only use one single letter, try again!")
    return False


def clear_console() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def check_keep_playing() -> bool:
    input_checked = False

    while not input_checked:
        print()

        user_choice = (
            input(
                "Would you like to play again? "
                "(Y)es / (N)o "
            )
            .lower()
            .strip()
        )

        input_checked, choice = check_user_input(
            user_choice
        )

    clear_console()
    return choice


def check_user_input(
    user_choice: str,
) -> tuple[bool, bool | None]:
    if user_choice in ["y", "yes"]:
        return True, True

    elif user_choice in ["n", "no"]:
        return True, False

    else:
        print(
            "only 'y', 'yes', 'n', 'no' "
            "are supported are valid answers"
        )
        return False, None


def get_random_word() -> str:
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def play_game() -> None:
    print("Welcome to Snowman Meltdown!")

    playing = True

    while playing:
        secret_word = get_random_word()
        mistakes = 0
        guessed_letters = []
        lives = len(STAGES) - 1
        game_won = False
        round = 1

        while lives > 0 and not game_won:
            print(f"ROUND: {round}")
            display_game_state(
                mistakes,
                secret_word,
                guessed_letters,
            )

            guess = get_user_guess(guessed_letters)
            clear_console()

            success = get_input_success(
                guess,
                secret_word,
            )

            mistakes = update_mistakes(
                mistakes,
                success,
            )

            guessed_letters = update_guessed_letters(
                guess,
                guessed_letters,
            )

            lives = update_lives(
                lives,
                success,
            )

            print("You guessed:", guess)

            game_won = check_game_won(
                secret_word,
                guessed_letters,
            )

            round += 1

        clear_console()

        get_final_message(
            lives,
            mistakes,
            secret_word,
            guessed_letters,
        )

        playing = check_keep_playing()

    print()
    print("Goodbye")