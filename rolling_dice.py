import random
from xml.dom.minidom import ProcessingInstruction

print("Press Enter for rolling dice & q for quit");

# choice = input("Press Enter to roll dice : ");


def roll_dice():
    while True:
        choice = input("Press Enter to roll dice 🎲: ");
        choice = choice.strip();
        if choice == "q":
            break;
        elif choice == "":
            numbers = random.randint(1,6);
            print(f"Rolling dice number is {numbers}");
        else:
            print("input is invalid");
    print("Game Over!!");
    again = input("Press Enter to Play Again : ").strip();
    if again == "":
        roll_dice();

roll_dice();


