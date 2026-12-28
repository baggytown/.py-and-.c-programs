import random
import numpy as np
try:
    print("=====")
    print("Housie")
    print("=====")

    def make_card():
        
        numbers = random.sample(range(1, 91), 9)
        return [numbers[0:3], numbers[3:6], numbers[6:9]]

    def print_card(card):
        print(np.array(card))


    def cross_out(card, number):
        for row in card:
            if number in row:
                index = row.index(number)
                row[index] = "X"
                return True
        return False

    def play_round(level):
        card = make_card()
        
        draw_pile = random.sample(range(1, 91), 90)
        called_numbers = set()
        
        print_card(card)
        print("Here is your card")
        
        for count, number in enumerate(draw_pile, start=1):
            called_numbers.add(number)
            print(f"Called number: {number} (Numbers called so far: {count})")
            
            choice = input("Cross out a number? Type yes or no, or HOUSIE if you have won: ").strip()
            
            if choice == "HOUSIE":
                print(f"Congratulations! You won in {count} numbers.")
                return True
                
            if choice.lower() == "yes":
                which = int(input("Which number do you need to cross out? "))
                if not cross_out(card, which):
                    print("That number is not on your card.")
                else:
                    print_card(card)
                    
            if level == 1:
                crossed = sum(cell == "X" for row in card for cell in row)
                if crossed >= 5 and choice == "HOUSIE":
                    print(f"Congratulations! Quick 5 win in {count} numbers!")
                    return True
            elif level == 2:
                if any(all(cell == "X" for cell in row) for row in card) and choice == "HOUSIE":
                    print(f"Congratulations! Row win in {count} numbers!")
                    return True
            elif level == 3:
                if all(cell == "X" for row in card for cell in row) and choice == "HOUSIE":
                    print(f"Congratulations! Full house win in {count} numbers!")
                    return True

        print("All 90 numbers have been called.")
        return False

    while True:
        level = int(input("What level would you like to play: 1. Quick 5, 2. Rowwise, 3. Full house: "))
        if level not in (1, 2, 3):
            print("Please choose 1, 2, or 3.")
            continue
        play_round(level)
        win = int(input("Would you like to play another round? 1. yes, 2. no: "))
        if win == 2:
            break
except ValueError:
    print("Error")