import random
import numpy as np
endgame=0
print("=====")
print("Housie")
print("=====")
def gamemaker():
    endround=0
    while endround ==0:
        randomnum=random.randint(1,90)
        print(randomnum)
        housie=input("Do you need to cross out a number, if you need housie then type in HOUSIE exactly. Otherwise pleasetype in yes or no exactly")
        if housie == "HOUSIE":
            win=int(input("Congrats, would you like to play another round? 1.yes, 2.no"))
            endround=1
            if win == 2:
                endgame=1
        elif housie == "yes":
            which=int(input("Which number do you need to cross out"))
            leveloneone=first[0]
            levelonetwo=first[1]
            levelonethree=first[2]
            leveltwoone=second[0]
            leveltwotwo=second[1]
            leveltwothree=second[2]
            levelthreeone=third[0]
            levelthreetwo=third[1]
            levelthreethree=third[2]
            if which == leveloneone:
                first=first[1:2]
                print(np.array[first, second, third])
            elif which == levelonetwo:
                firstf=first[0]
                first=firstf+first[2]
                print(np.array[first,second,third])
            elif which == levelonethree:
                first=first[0:1]
                print(np.array[first,second,third])
            elif which == leveltwoone:
                second=second[1:2]
                print(np.array[first,second,third])
            elif which == leveltwotwo:
                
    
while endgame != 1:
    level=int(input("What level would you like to play: 1. Quick 5, first person to cross out 5 numbers wins, 2.Rowwise numbers, if you get a row on the top, middle or bottum, you win, or 3. Full house, get all numbers crossed out."))
    if level == 1:
        cardnums=random.randint(1,100)
        first=[random.randint(1,100),random.randint(1,100),random.randint(1,100)]
        second=[random.randint(1,100),random.randint(1,100),random.randint(1,100)]
        third=[random.randint(1,100),random.randint(1,100),random.randint(1,100)]
        print(np.array([first,second,third]))
        print("Here is your card")