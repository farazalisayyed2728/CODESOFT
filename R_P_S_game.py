import random

def play_game():
    choices = ["rock", "paper", "scissors"]

    user = input("Enter your choice (rock, paper, scissors): ").lower()
    computer = random.choice(choices)

    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")

    if user == computer:
        print("It's a tie! ")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win ")

    elif user in choices:
        print("You lose!")

    else:
        print("Invalid input!")


while True:
    play_game()
    again = input("\nPlay again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing")
        break
