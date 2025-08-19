import random
import os
import time

def Screen():
    os.system('CLS' if os.name == 'nt' else 'clear')

Animal = ["Dog", "Cat", "Bird","Mouse"]
Animal *= 2
random.shuffle(Animal)

board = ["?"] * len(Animal)
reveal = [False] * len(Animal)

def Show():
    print("\nPositions:")
    print(" ".join([f"{i + 1:2}" for i in range(len(board))]))
    print("Cards:")
    print(" ".join([f"{card:3}" for card in board]))
    print(" ")

matchFound = 0
totalPair = len(Animal) // 2

while matchFound < totalPair:
    Screen()
    Show()

    try:
        choice1 = int(input("Choose your first card: ")) - 1
        choice2 = int(input("Choose your second card: ")) - 1
    except ValueError:
        print("Invalid input. Enter correct number.")
        time.sleep(1.5)
        continue

    if (choice1 < 0 or choice1 >= len(Animal) or
        choice2 < 0 or choice2 >= len(Animal) or
        choice1 == choice2 or reveal[choice1] or reveal[choice2]):
        print("Invalid choice. Try again.")
        time.sleep(1.5)
        continue

    # Reveal the chosen cards
    board[choice1] = Animal[choice1]
    board[choice2] = Animal[choice2]

    Screen()
    Show()
    time.sleep(2)  

    if Animal[choice1] == Animal[choice2]:
        print(" Match Found!")
        reveal[choice1] = reveal[choice2] = True
        matchFound += 1
    else:
        print(" Match not Found")
        time.sleep(1.5)
        board[choice1] = "?" if not reveal[choice1] else Animal[choice1]
        board[choice2] = "?" if not reveal[choice2] else Animal[choice2]

    time.sleep(1.5)

Screen()
Show()
print("Congrats! You matched all the words!")