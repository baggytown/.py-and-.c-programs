class Car:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.salary = salary
    def display(self):
        print("Car brand:", self.brand)
        print("Car Model:",self.model)
        print("Car Salary:",self.salary)
    def __del__(self):
        print("Car info has been destroyed")
car1 = Car(101,"Rahul",3000)
car2 = Car(102,"Priya",5000)
car3 = Car("Honda","")
print("Car Details")
print("---------------------------------")
car1.display()
print("---------------------------------")
car2.display()
print("---------------------------------")
car3.display()