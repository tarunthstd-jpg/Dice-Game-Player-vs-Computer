import random

def roll_dice():
    return random.randint(1, 6)
def play_game():
    player_score = 0
    computer_score = 0
    rounds = int(input("Enter number of rounds: "))
    for i in range(1, rounds + 1):
        print(f"\n--- Round {i} ---")
        input("Press Enter to roll dice...")
        player_roll = roll_dice()
        computer_roll = roll_dice()
        print("You rolled:", player_roll)
        print("Computer rolled:", computer_roll)
        if player_roll > computer_roll:
            print("You win this round!")
            player_score += 1
        elif computer_roll > player_roll:
            print("Computer wins this round!")
            computer_score += 1
        else:
            print("It's a tie!")
    print("\nFinal Score:")
    print("You:", player_score)
    print("Computer:", computer_score)
    if player_score > computer_score:
        print("You are the winner!")
    elif computer_score > player_score:
        print(" Computer wins!")
    else:
        print(" Match Draw!")
play_game()
