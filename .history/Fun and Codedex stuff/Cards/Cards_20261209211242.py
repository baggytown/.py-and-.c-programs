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
        housie=input("Do you have a housie, if you do type in HOUSIE exactly")
        if housie == "HOUSIE":
            win=int(input("Congrats, would you like to play another round? 1.yes, 2.no"))
            endround=1
            if win == 2:
                endgame=1
    
