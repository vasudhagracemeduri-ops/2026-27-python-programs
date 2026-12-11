class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Getter Method
    def get_marks(self):
        return self.__marks

    # Setter Method
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks!")

# Creating an object
s1 = Student("Rahul", 85)

print("Student Name:", s1.name)

# Using Getter
print("Original Marks:", s1.get_marks())

# Using Setter
s1.set_marks(95)

print("Updated Marks:", s1.get_marks())
