# hangman's game
import random

words = ["apple", "orange", "banana", "mango", "cherry"]
hangman_list = {
    0: ("   ", "   ", "   "),
    1: (" O ", "   ", "   "),
    2: (" O ", " | ", "   "),
    3: (" O ", "/| ", "   "),
    4: (" O ", "/|\\ ", "   "),
    5: (" O ", "/|\\", "/  "),
    6: (" O ", "/|\\", "/ \\"),
}


def wrong_guesses(wrong_guess_count):
    print("---------------------")
    for row in hangman_list[wrong_guess_count]:
        print(row)
    return print("---------------------")


def display_hint(hint):
    print(" ".join(hint))


def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    wrong_guess_count = 0
    is_running = True
    prev_guesses = set()
    show_retry_screen = False

    while is_running:
        show_retry_screen = False
        display_hint(hint)
        wrong_guesses(wrong_guess_count)
        guess = input("Enter a letter to guess the word: ").lower()

        if not guess.isalpha():
            print("Invalid input!")
            continue

        if guess in prev_guesses:
            print(f"{guess} already guessed")

        prev_guesses.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_guess_count += 1

        if wrong_guess_count == len(hangman_list) - 1:
            print(f"☠️  you are a dead meat! correct answer was {answer}")
            show_retry_screen = True
        if answer == "".join(hint):
            print(f"🥳 🪅 🎊  your cracked it mate!!!")
            print(f"No of guess 🤔: {wrong_guess_count} ")
            print(f"Correct ✔️  answer: {answer} 🍾")
            show_retry_screen = True

        if show_retry_screen:
            re_match = input("Do you want to try again? (Y/N): ").lower()
            if re_match == "y":
                wrong_guess_count = 0
                answer = random.choice(words)
                prev_guesses = set()
                hint = ["_"] * len(answer)
                continue
            else:
                is_running = False


if __name__ == "__main__":
    main()
