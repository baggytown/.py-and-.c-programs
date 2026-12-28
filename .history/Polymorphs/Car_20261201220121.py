class Car:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price
    def display(self):
        print("Car brand:", self.brand)
        print("Car Model:",self.model)
        print("Car Salary:",self.price)
    def __del__(self):
        print("Car info has been destroyed")
car1 = Car("Ferrari","GX",1000000)
car2 = Car("Toyota","Prius",19000)
car3 = Car("Honda","Civic",10000)
print("Car Details")
print("---------------------------------")
car1.display()
print("---------------------------------")
car2.display()
print("---------------------------------")
car3.display()