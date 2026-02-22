# Polymorphism is a fundamental concept in object-oriented programming that allows objects of different classes to be treated as objects of a common superclass. It enables a single interface to represent different underlying forms (data types). In Python, polymorphism can be achieved through method overriding and duck typing.
class Square:
    def draw(self): 
        return "draw square"
class Circle:
    def draw(self):
            return "draw circle"

# Create the objects
my_square = Square()
my_Circle = Circle()

my_shapes =[my_square,my_Circle]
for shape in my_shapes:
     print(shape.draw())
 
