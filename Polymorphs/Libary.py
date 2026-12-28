class Library:
    
    def __init__(self, name):
        self.name = name
        print(f"{self.name} has been created.")

    
    def __del__(self):
        print(f"{self.name} object is destroyed.")


my_library = Library("City Central Library")


del my_library
