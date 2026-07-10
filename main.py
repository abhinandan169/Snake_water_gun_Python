import random
'''
1 for snake
-1 for water
0  for gun
'''
computer = random.choice([-1, 0, 1])
youdict = {"s": 1, "w": -1 , "g": 0}
reversedict = {1: "snake", -1: "water", 0: "gun"}

youstr = input("Enter your choice (s/w/g): ")

if youstr not in youdict:
    print("Invalid choice! Enter s, w or g only!")
else:
    you = youdict[youstr]
    print(f"You chose {reversedict[you]}\ncomputer chose {reversedict[computer]}")
    
    if(computer == you):
        print("it's a draw")
    else:
        if(computer == -1 and you == 1):
            print("You win")
        elif(computer == -1 and you == 0):
            print("You Lose")
        elif(computer == 1 and you == -1):
            print("You Lose")
        elif(computer == 1 and you == 0):
            print("You Win!")
        elif(computer == 0 and you == -1):
            print("You Win!")
        elif(computer == 0 and you == 1):
            print("You Lose")
        else:
            print("Something went wrong!")
