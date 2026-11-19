import math
import random
try:
    print("Welcome To The Greatest Math Quiz In The World")
    end=int(input("How many questions"))
    while end != :
        firstnum=random.randint(1,100)
        secondnum=random.randint(1,100)
        opera=random.randint(1,4)
        if opera==1:
            p=int(input(f"Solve this: {firstnum}+ {secondnum}"))
            m=firstnum+secondnum

        if opera==2:
            print(f"Solve this: {firstnum}- {secondnum}")
except:
    print("thank you")