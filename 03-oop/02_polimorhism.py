# Polymorhipsm: different object classes can share the same method name, and those methods can be
# called from the same place even though a variety of different objects might be passed in.

class Dog:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return self.name + " says WOOFF!"
    
class Cat:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return self.name + " says MEOW!"
    
felix = Dog("Felix")
isis = Cat("Isis")

for pet in [felix, isis]:
    print(pet.speak())

def pet_speak(pet):
    print(pet.speak())
pet_speak(felix)
pet_speak(isis)

# Abstract Class: used as a baseclass only, this is one that never expects to be instantiated.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass must implement abstract method")
    
class Horse(Animal):
    def speak(self):
        return self.name + " says Whinny!"
    
class Goat(Animal):
    def speak(self):
        return self.name + " says Meeeeh!"
    
fafenkugel = Horse("Fafenkugel")
kecskeee = Goat("Kecskeee")
print(fafenkugel.speak())
print(kecskeee.speak())