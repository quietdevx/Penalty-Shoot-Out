import random

print("--------------------------------------------------")
print("Welcome to the penalty Shootout!")
print("--------------------------------------------------")

goals = 0
player_shot = -1
goalkeeper_pos = 4

goal = [
    "", "", "",
    "", "@", "",
    "", "", "",
]

def print_goal():
    print(f"Goal:\n{goal[0]} | {goal[1]} | {goal[2]}\n------\n{goal[3]} | {goal[4]} | {goal[5]}\n------\n{goal[6]} | {goal[7]} | {goal[8]}\n")

def game_tut():
    print("Game tutorial: The game is simple; you have to score a penalty shot.\nYou can choose where to shoot and the goalkeeper will jump to save it.\nThe @ symbol represents the goalkeeper and the * represents the ball.\nGood luck!")
    start_game = input("Do you want to start? Y/N: ").strip().upper()
    if start_game == "Y":
        print("Good luck!\n")
        print_goal()
    else:
        print("Goodbye!")
        exit()

def shoot():
    global player_shot
    print("Where do you want to shoot?\n")
    print("Top right, top center, top left, middle right, middle center, middle left, bottom right, bottom center, bottom left\n")
    shot = input("Choose a number (1-9): ")
    if shot == "1":
        goal[0] = "*"
        player_shot = 0
    elif shot == "2":
        goal[1] = "*"
        player_shot = 1
    elif shot == "3":
        goal[2] = "*"
        player_shot = 2
    elif shot == "4":
        goal[3] = "*"
        player_shot = 3
    elif shot == "5":
        goal[4] = "*"
        player_shot = 4
    elif shot == "6":
        goal[5] = "*"
        player_shot = 5
    elif shot == "7":
        goal[6] = "*"
        player_shot = 6
    elif shot == "8":
        goal[7] = "*"
        player_shot = 7
    elif shot == "9":
        goal[8] = "*"
        player_shot = 8
    else:
        print("Invalid input!")
        shoot()
    print_goal()
    
def save():
    global goalkeeper_pos
    # Clear old goalkeeper position
    for i in range(9):
        if goal[i] == "@":
            goal[i] = ""
    # Pick new random position
    goalkeeper_pos = random.randint(0, 8)
    # Place goalkeeper at new position
    goal[goalkeeper_pos] = "@"
    print_goal()

def check_win():
    global goalkeeper_pos, player_shot
    # Check if goalkeeper saved it
    if player_shot == goalkeeper_pos:
        print("Keeper saved your shot!")
    else:
        print("You scored!")
        global goals
        goals += 1
        print(f"Goals: {goals}")

def play_multiple():
    global player_shot, goalkeeper_pos
    play_again = input("Do you want to play again? Y/N: ").strip().upper()
    if play_again == "Y":
        print("Good luck!")
        goal.clear()
        # Repopulate with empty strings
        for i in range(9):
            goal.append("")
        # Reset goalkeeper to center
        goalkeeper_pos = 4
        goal[4] = "@"
        # Reset player shot
        player_shot = -1
        main()
    else:
        print("Goodbye!")
    exit()

def main():
    print_goal()
    shoot()
    save()
    check_win()
    play_multiple()
    
game_tut()
main()