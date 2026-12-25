
import random

choices = ["sang", "kaghaz", "qhichi"]

winning_choices = {
    ("sang", "qhichi"),
    ("qhichi", "kaghaz"),
    ("kaghaz", "sang"),
}

winning_score = 3

player_score = 0
computer_score = 0
draw_count = 0

print("Welcome to Sang, Kaghaz, Qhichi!")
print("First player to reach 3 points wins.")
print("Enter: sang, kaghaz, or qhichi")

while player_score < winning_score and computer_score < winning_score:

    player_choice = input("\nPlease make your choice: ").strip().lower()

    if player_choice not in choices:
        print("Invalid choice! Try again.")
        continue

    computer_choice = random.choice(choices)

    if player_choice == computer_choice:
        draw_count += 1
        print("It's a draw!")

    elif (player_choice, computer_choice) in winning_choices:
        player_score += 1
        print("You win this round!")

    else:
        computer_score += 1
        print("Computer wins this round!")

    print(
        f"YOU: ({player_score}) {player_choice}"
        f"    COM: ({computer_score}) {computer_choice}"
    )

    print(f"Total draws: {draw_count}")

if player_score > computer_score:
    print("\nYOU WIN!")
else:
    print("\nYOU LOSE :(")

print("\nFinal Results:")
print(f"YOU: {player_score}")
print(f"COM: {computer_score}")
print(f"DRAWS: {draw_count}")
