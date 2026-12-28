class Library:
    # Constructor
    def __init__(self, name):
        self.name = name
        print(f"{self.name} has been created.")

    # Destructor
    def __del__(self):
        print(f"{self.name} object is destroyed.")

# Create an instance
my_library = Library("City Central Library")

# Explicitly delete the object to trigger the destructor
del my_library
