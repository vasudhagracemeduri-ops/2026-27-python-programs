class Student:
    school = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Class Method
    @classmethod
    def display_school(cls):
        print("School:", cls.school)

    # Static Method
    @staticmethod
    def message():
        print("Welcome to Python Programming!")


# Creating an object
s1 = Student("Rahul", 85)

# Calling methods
print("Instance Method:")
s1.display()

print("\nClass Method:")
Student.display_school()

print("\nStatic Method:")
Student.message()
