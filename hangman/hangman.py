import random


WORDS = ["apple", "tiger", "house", "river", "plane"]
MAX_INCORRECT_GUESSES = 6


def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = []
    incorrect_guesses = 0

    print("Welcome to Hangman!")
    print(f"You have {MAX_INCORRECT_GUESSES} incorrect guesses allowed.\n")

    while True:
        displayed_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word += letter + " "
            else:
                displayed_word += "_ "

        print("Word:", displayed_word.strip())
        print("Guessed letters:", " ".join(guessed_letters) if guessed_letters else "None")
        print(f"Incorrect guesses left: {MAX_INCORRECT_GUESSES - incorrect_guesses}")

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct!\n")
        else:
            incorrect_guesses += 1
            print("Wrong guess.\n")

        all_guessed = True
        for letter in secret_word:
            if letter not in guessed_letters:
                all_guessed = False
                break

        if all_guessed:
            print(f"You win! The word was '{secret_word}'.")
            break

        if incorrect_guesses >= MAX_INCORRECT_GUESSES:
            print(f"You lose! The word was '{secret_word}'.")
            break


if __name__ == "__main__":
    play_hangman()
