import random as ran
deck=[2,3,4,5,6,7,8,9,10,10,10,10,11]
def deal():
    for i in range(2):
        your=ran.randint(deck)
        deck.pop(your)
        print(your)
def dealdeal():
    dealer=ran.randint(deck)
def hit():
    