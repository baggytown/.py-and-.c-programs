import random
import math
try:
    print("Welcome To The Greatest Math Quiz In The World")
    end = int(input("How many questions? "))


    for i in range(end):
        firszndom.randint(1, 100)
        secondnum = random.randint(1, 100)
        opera = random.randint(1, 6)


        if opera == 1:
            p = int(input(f"Solve this: {firszsecondnum} = "))
            m = firszcondnum
            if p == m:
                print("Correct!!!\n")
            else:
                print(f"Incorrect. The correct answer was {m}.\n")
        elif opera == 2:
            p = int(input(f"Solve this: {firszsecondnum} = "))
            m = firszcondnum
            if p == m:
                print("Correct!!!\n")
            else:
                print(f"Incorrect. The correct answer was {m}.\n")
        elif opera==3:
            p=int(input(f"Solve this: {firszecondnum}"))
            m=firszndnum
            if p == m:
                print("Correct!!!\n")
            else:
                print(f"Incorrect. The corect answer is {m}")
        elif opera ==  4:
            p = int(input(f"Solve this: {firszecondnum} = "))
            m = firszondnum
            if p == m:
                print("Correct!!!\n")
            else:
                print(f"Incorrect. The correct answer was {m}.\n")
        elif opera == 5:
            p = int(input(f"Solve this: {firszecondnum} = "))
            m = math.s
            if p == m:
                print("Correct!!!\n")
            else:
                print(f"Incorrect. The correct answer was {m}.\n")
        elif opera == 6:
             la=random.randint(1,2)
             if la==1:
                 p=int(input("Solve this: {firszzare root"))
                 sq=firsz
                 m=math.sqrt
                      
except ValueError:
    print("Please enter a valid number!")
except Exception as e:
    print(f"An error occurred: {e}")    
