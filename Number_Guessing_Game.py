import random

def show_menu():
    print("\n*****************************")
    print(" 🎮 NUMBER GUESSING GAME 🎮")
    print("*******************************")
    print("1. Easy Level")
    print("2. Medium Level")
    print("3. Hard Level")
    print("4. Exit")
    print("********************************")

def play_game(max_number, max_attempts):
    secret_number = random.randint(1, max_number)
    attempts = 0

    print(f"\nI have selected a number between 1 and {max_number}")
    print(f"You have {max_attempts} attempts to guess it!")

    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess > secret_number:
                print("📈 Too High!")
            elif guess < secret_number:
                print("📉 Too Low!")
            else:
                print("\n🎉 CONGRATULATIONS!")
                print("You guessed the correct number!")
                print("Attempts used:", attempts)
                score = (max_attempts - attempts + 1) * 10
                print("Your Score:", score)
                return

        except ValueError:
            print("⚠️ Please enter a valid number!")

        print("Attempts left:", max_attempts - attempts)

    print("\n❌ GAME OVER!")
    print("The correct number was:", secret_number)

def main():
    while True:
        show_menu()
        choice = input("Select your choice (1-4): ")

        if choice == "1":
            play_game(10, 3)
        elif choice == "2":
            play_game(50, 5)
        elif choice == "3":
            play_game(100, 7)
        elif choice == "4":
            print("\nThank you for playing! 👋")
            break
        else:
            print("❌ Invalid choice! Try again.")

        replay = input("\nDo you want to play again? (yes/no): ").lower()
        if replay != "yes":
            print("\nGoodbye! Have a nice day 😊")
            break
main()