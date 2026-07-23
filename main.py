import random
'''
1 for snake
-1 for water
0  for gun
'''

youdict = {"s": 1, "w": -1, "g": 0}
reversedict = {1: "snake", -1: "water", 0: "gun"}

while True:
    youstr = input("Enter your choice (s/w/g) or 'q' to quit: ").lower()

    if youstr == "q":
        print("Thanks for playing! Bye 👋")
        break

    if youstr not in youdict:
        print("Invalid choice! Enter s, w or g only!\n")
        continue

    computer = random.choice([-1, 0, 1])
    you = youdict[youstr]
    print(f"You chose {reversedict[you]}\ncomputer chose {reversedict[computer]}")

    if computer == you:
        print("it's a draw\n")
    else:
        if computer == -1 and you == 1:
            print("You win\n")
        elif computer == -1 and you == 0:
            print("You Lose\n")
        elif computer == 1 and you == -1:
            print("You Lose\n")
        elif computer == 1 and you == 0:
            print("You Win!\n")
        elif computer == 0 and you == -1:
            print("You Win!\n")
        elif computer == 0 and you == 1:
            print("You Lose\n")
        else:
            print("Something went wrong!\n")
