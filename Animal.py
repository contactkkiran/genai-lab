class Animal:
    def __init__(self,name):
        self.name = name
    def eat(self):
        return f"{self.name} is eating"
class cat(Animal):
    def meow(self):
        return "meow"
a1 = cat("Cat")
print(a1.eat())