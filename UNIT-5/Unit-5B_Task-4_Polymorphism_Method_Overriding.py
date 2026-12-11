# Parent Class
class Animal:
    def sound(self):
        print("Animals make different sounds")

# Child Class 1
class Dog(Animal):
    def sound(self):
        print("Dog barks")

# Child Class 2
class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Creating objects
a = Animal()
d = Dog()
c = Cat()

# Calling methods
a.sound()
d.sound()
c.sound()
