import random

print("ROCK, PAPER, SCISSORS")

items = ["rock", "paper", "scissors"]
computer = random.choice(items)

guess = input("Input your choice: ").lower()

if guess not in items:
    print("Please type rock, paper or scissors.")
elif guess == computer:
    print("It's a tie")
elif (
    (guess == "rock" and computer == "scissors") or
    (guess == "paper" and computer == "rock") or
    (guess == "scissors" and computer == "paper")
):
    print("You win!")
else:
    print("You lose, try again")

print("Computer chose:", computer)