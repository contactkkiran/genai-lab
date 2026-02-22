# Inheritance allows a child class to inherit attributes and methods from a parent class. Method overriding occurs when a child class provides a specific implementation of a method that is already defined in its parent class. This allows the child class to modify or extend the behavior of the inherited method.
# Parent class (Base class)
class Shape:
    def draw(self):
        return "Drawing a generic shape"

# Child class 1 - Overrides draw()
class Square(Shape):
    def draw(self):
        return "Drawing a square"

# Child class 2 - Overrides draw()
class Circle(Shape):
    def draw(self):
        return "Drawing a circle"

# Child class 3 - Overrides draw()
class Triangle(Shape):
    def draw(self):
        return "Drawing a triangle"

# Polymorphic behavior
shapes = [Square(), Circle(), Triangle(), Shape()]

print("=== Method Overriding Polymorphism ===")
for shape in shapes:
    print(shape.draw())
