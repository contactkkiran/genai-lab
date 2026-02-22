class Dog: 
    # The Constructor: Sets up the initial attributes
    def __init__(self,breed,name):
        self.breed = breed
        self.name = name

    def bark(self):
        return f"{self.name} says wolf"
    
dog1 =  Dog("Golden Retriever","Roger" )
dog2 = Dog( "German Shepard","Max")

print(dog1.name)
print(dog2.bark())



    