import random as ran
try:
    end=0
    while end != 1:
        deck=[2,3,4,5,6,7,8,9,10,10,10,10,11]
        def deal():
            your=ran.randint(deck)
            deck.pop(your)
            print(your)
            youred=ran.randint(deck)
            deck.pop(youred)
        def dealdeal():
            dealer=ran.randint(deck)
            deck.pop()
        def hit():
        