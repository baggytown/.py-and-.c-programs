class Employee:
    def __init__(self,empid,name,salary):
        self.empid = empid
        self.name = name
        self.salary = salary
    def display(self):
        print("Employee id:", self.empid)
        print("Employee name:",self.name)
        print("Employee Salary:",self.salary)
    def __del__(self):
        print("Employee object has been destroyed")
emp1 = Employee(101,"Rahul",3000)
emp2 = Employee(102,"Priya",5000)
emp3 = Employee(103,"Siya",7000)
print("Employee Details")
print("---------------------------------")
emp1.display()
print("---------------------------------")
emp2.display()
print("---------------------------------")
emp3.display()