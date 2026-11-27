import time
import random

# Define colors and enemies
colors = ['blue', 'green', 'red', 'purple', 'orange']
names = ["Pirate", "Monster", "Brinecat", "Soilface", "Ghosteyes"]

# Randomly choose a wand color and an enemy name 
wand_color = random.choice(colors)
enemy = random.choice(names)
game_over = False

def print_pause(statement):
    print(statement)
    time.sleep(2)

def check(statement):
    while statement not in ["1", "2"]:
        statement = input("Please enter a valid input, would you like to choose 1 or 2? ")
    return statement
    
    
def light_street():
    print_pause("You approach the door of the house.")
    print_pause(f"You are about to knock when the door opens and out steps a {enemy}.")
    print_pause(f"Eep! This is the {enemy}'s house!")
    print_pause(f"The {enemy} finds you!")
    print_pause("You feel a bit under-prepared for this, what with only having a tiny, rusty old magic wand.")
    print_pause("Enter 1 to cast a spell.")
    print_pause("Enter 2 to run away.")
    choice = check(input("Please enter 1 or 2: "))
    if choice == "1":
        cast_spell()
    elif choice == "2":
        run_away()

def dark_street():
    print_pause("You peer cautiously into the cave.")
    print_pause("It turns out to be only a very small cave.")
    print_pause("Your eye catches a glint of metal behind a rock.")
    print_pause("You have found the magical wand of Ogoroth!")
    print_pause("You discard your rusty old magic wand and take the wand of Ogoroth with you!")
    print_pause("You walk back to the field.")
    print_pause("Enter 1 to knock on the door of the house.")
    print_pause("Enter 2 to peer into the cave.")
    choice = check(input("Please enter 1 or 2: "))
    if choice == "1":
        knock_door()
    elif choice == "2":
        peer_cave()

def cast_spell():
    outcomes = ["success", "failure", "partial success"]
    outcome = random.choice(outcomes)
    if outcome == "success":
        print_pause("Your spell was successful!")
    elif outcome == "failure":
        print_pause("Your spell failed!")
    else:
        print_pause("Your spell was partially successful!")
    end_game()

def run_away():
    print_pause("You run away safely.")
    end_game()

def knock_door():
    print_pause("You knock on the door and find a friendly villager.")
    print_pause("The villager thanks you for your bravery and gives you a reward.")
    end_game()

def peer_cave():
    print_pause("You peer into the cave and find a hidden treasure!")
    end_game()

def end_game():
    play_again = input("Game over. If you want to play again, enter 'y'. If you don't, enter 'n': ")
    while play_again not in ["y", "n"]:
        play_again = input("Please enter a valid input. If you want to play again, enter 'y'. If you don't, enter 'n': ")
    if play_again == "y":
        main()
    else:
        print("You were playing Enas's adventure game. You are welcome to play again anytime...")

def play_game():
    global game_over
    total_score = 2
    game_over = False

    print_pause("You find yourself standing alone, walking in a really dark open field.")
    print_pause("Rumor has it that a wicked fairy is somewhere around here, and has been terrifying the nearby village.")
    print_pause("In front of you is a light open street.")
    print_pause("To your right is a dark street.")
    print_pause(f"In your hand you hold your trusty (but not very effective) rusty old magic wand of color {wand_color}.")
    
    print_pause("Enter 1 to walk into the light street.")
    print_pause("Enter 2 to turn right.")
    print_pause("What would you like to do? ")
    infiltrated_option = check(input("Please enter 1 or 2: "))

    while not game_over:
        if infiltrated_option == "1":
            print_pause("You approach the door of the house.")
            print_pause(f"You are about to knock when the door opens and out steps a {enemy}.")
            print_pause(f"Eep! This is the {enemy}'s house!")
            print_pause(f"The {enemy} finds you!")
            print_pause("You feel a bit under-prepared for this, what with only having a tiny, rusty old magic wand.")
            infiltrated_option1 = check(input("Would you like to (1) cast a spell or (2) run away? "))

            if infiltrated_option1 == "1":
                total_score += 2
            elif infiltrated_option1 == "2":
                total_score -= 2

            print(f"Your score is: {total_score}")
            if total_score <= 0:
                game_over = True
                play_again = input("Game over, if you want to play again enter y, and if you don't just enter n: ")
            else:
                game_over = False
                play_again = input("You won! If you want to play again enter y, and if you don't just enter n: ")

            while play_again not in ["y", "n"]:
                play_again = input("Please enter a valid input, if you want to play again enter y, and if you don't just enter n: ")

            if play_again == "y":
                main()
            else:
                print("You were playing Enas's adventure game, you are welcome anytime to play again...")
            break

        elif infiltrated_option == "2":
            print_pause("You peer cautiously into the cave.")
            print_pause("It turns out to be only a very small cave.")
            print_pause("Your eye catches a glint of metal behind a rock.")
            print_pause("You have found the magical wand of Ogoroth!")
            print_pause("You discard your rusty old magic wand and take the wand of Ogoroth with you!")
            print_pause("You walk back to the field.")
            print_pause("Enter 1 to knock on the door of the house.")
            print_pause("Enter 2 to peer into the cave.")
            print_pause("What would you like to do? ")
            infiltrated_option2 = check(input("Please enter 1 or 2: "))

            if infiltrated_option2 == "1":
                total_score += 2
            elif infiltrated_option2 == "2":
                total_score -= 2

            print(f"Your score is: {total_score}")

            if total_score <= 0:
                game_over = True
                play_again = input("Game over, if you want to play again enter y, and if you don't just enter n: ")
            else:
                game_over = False
                play_again = input("You won! If you want to play again enter y, and if you don't just enter n: ")

            while play_again not in ["y", "n"]:
                play_again = input("Please enter a valid input, if you want to play again enter y, and if you don't just enter n: ")

            if play_again == "y":
                main()
            else:
                print("You were playing Enas's adventure game, you are welcome anytime to play again...")
            break

def main():
    play_game()

if __name__ == "__main__":
    main()

