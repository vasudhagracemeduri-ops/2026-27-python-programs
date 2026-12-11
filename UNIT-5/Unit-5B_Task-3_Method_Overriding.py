# Parent Class
class Animal:
    def sound(self):
        print("Animal makes a sound")

# Child Class
class Dog(Animal):
    def sound(self):
        print("Dog barks")

# Creating objects
a = Animal()
d = Dog()

print("Parent Class:")
a.sound()

print("Child Class:")
d.sound()
