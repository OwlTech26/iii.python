class Dog():
    # Class object attributes
    species = 'mammal'

    # Attributes
    def __init__(self, breed, name, spots): # Constructor, 'self' refers to the current instance of the class
        self.breed = breed
        self.name = name
        self.spots = spots
    
    # Methods / Operations
    def bark(self, sheep):
        print("WOOFF! My name is {} and I guard {} sheeps.".format(self.name, sheep))

my_dog = Dog(breed='HunShep', name='Batur', spots=False)

print(my_dog.species, my_dog.breed, my_dog.name, my_dog.spots)
my_dog.bark(9)

class Circle():
    # Class object attributes
    pi = 3.14

    # Attributes
    def __init__(self, radius=1.0):
        self.radius = radius
        self.area = radius**2*Circle.pi

    # Methods
    def get_circumference(self):
        return 2*self.radius*self.pi        
    
circ1 = Circle()
print(f'Circumference: {circ1.get_circumference()}, area: {circ1.area}')
circ1 = Circle(30)
print(f'Circumference: {circ1.get_circumference()}, area: {circ1.area}')

# Inheritance
class Animal(): # Base Class
    def __init__(self):
        print("Animal Created.")
    def who_am_i(self):
        print("I am an animal.")
    def eat(self):
        print("I am eating.")

class NewDog(Animal): # Derived Class
    def __init__(self):
        Animal.__init__(self)
        print("Dog created.")
    
    def who_am_i(self):
        print("A new dog.")

    def bark(self):
        print("Wahuuuur!")

new_dog = NewDog()
new_dog.eat() # The derived class inherits the functionality of the base class.
new_dog.who_am_i() # The derived class modifies existing behavior of the base class.
new_dog.bark() # The derived class extends the functionality of the base class.
