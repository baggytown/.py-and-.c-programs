class Car:
    def __init__(self,brand,name,salary):
        self.brand = brand
        self.name = name
        self.salary = salary
    def display(self):
        print("Employee id:", self.brand)
        print("Employee name:",self.name)
        print("Employee Salary:",self.salary)
    def __del__(self):
        print("Employee object has been destroyed")
car1 = Employee(101,"Rahul",3000)
car2 = Employee(102,"Priya",5000)
car3 = Employee(103,"Siya",7000)
print("Employee Details")
print("---------------------------------")
car1.display()
print("---------------------------------")
car2.display()
print("---------------------------------")
car3.display()