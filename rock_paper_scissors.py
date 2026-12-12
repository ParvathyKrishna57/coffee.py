
import random

choices = ["rock", "paper", "scissors"]

print("================================")
print("      ROCK PAPER SCISSORS")
print("================================")

user_score = 0
computer_score = 0

while True:
    print("\nChoose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "0":
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice! Try again.")
        continue

    user_choice = choices[int(choice) - 1]
    computer_choice = random.choice(choices)

    print("\nYou chose:", user_choice)
    print("Computer chose:", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win!")
        user_score += 1

    else:
        print("Computer wins!")
        computer_score += 1

    print("\nYour score:", user_score)
    print("Computer score:", computer_score)

print("\n========== FINAL SCORE ==========")
print("Your score:", user_score)
print("Computer score:", computer_score)
print("Thanks for playing!")
