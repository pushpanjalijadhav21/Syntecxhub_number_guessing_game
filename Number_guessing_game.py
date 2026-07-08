import random

best_score = None

while True:
    print("\n===== NUMBER GUESSING GAME =====")
    print("Select Difficulty:")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    difficulty = input("Enter your choice (1-3): ")

    if difficulty == "1":
        limit = 10
    elif difficulty == "2":
        limit = 50
    elif difficulty == "3":
        limit = 100
    else:
        print("Invalid choice! Please try again.")
        continue

    secret_number = random.randint(1, limit)
    attempts = 0

    print(f"\nI have selected a number between 1 and {limit}.")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too Low! Try again.")
            elif guess > secret_number:
                print("Too High! Try again.")
            else:
                print(f"\nCongratulations! You guessed the number in {attempts} attempts.")

                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("🎉 New Best Score!")

                print("Best Score:", best_score)
                break

        except ValueError:
            print("Please enter a valid number.")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thank you for playing!")
        break