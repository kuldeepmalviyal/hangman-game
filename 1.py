import random

words = ["python", "computer", "program", "keyboard", "monitor"]

while True:
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    display = ["_"] * len(word)

    print("\n===== HANGMAN GAME =====")

    while wrong_guesses < max_wrong and "_" in display:
        print("\nWord:", " ".join(display))
        print("Wrong guesses left:", max_wrong - wrong_guesses)

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
            print("Correct!")
        else:
            wrong_guesses += 1
            print("Wrong!")

    if "_" not in display:
        print("\nCongratulations! You guessed the word:", word)
    else:
        print("\nGame Over!")
        print("The correct word was:", word)

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break   