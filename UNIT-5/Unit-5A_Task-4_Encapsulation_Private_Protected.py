class Student:
    def __init__(self):
        self.name = "Rahul"       # Public variable
        self._age = 20            # Protected variable
        self.__marks = 85         # Private variable

    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)


# Creating an object
s1 = Student()

print("Student Details:")
s1.display()

# Accessing public and protected variables
print("\nPublic Variable:", s1.name)
print("Protected Variable:", s1._age)

# Accessing private variable through a method
print("Private Variable:", s1._Student__marks)
