import random
import winsound

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("Guess a number between 1 and 10.")

    number = random.randint(1, 10)
    guess = None
    loss_count = 0

    while guess != number:
        user_input = input("Your guess: ")

        if not user_input.isdigit():
            print("❌ Invalid input! Please enter a number.")
            winsound.PlaySound("invalid.wav", winsound.SND_FILENAME)
            continue

        guess = int(user_input)

        if guess == number:
            print("🎉 You WON!")
            print("🎊" * 5)
            winsound.PlaySound("win.wav", winsound.SND_FILENAME)
            loss_count = 0
            break
        else:
            loss_count += 1
            print("❌ You lost! Try again.")
            print("👎" * loss_count)
            winsound.PlaySound("lose.wav", winsound.SND_FILENAME)

number_guessing_game()
