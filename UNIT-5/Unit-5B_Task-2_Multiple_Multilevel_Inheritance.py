# Parent Class 1
class Father:
    def father_property(self):
        print("Father has a car")

# Parent Class 2
class Mother:
    def mother_property(self):
        print("Mother has a house")

# Child Class
class Child(Father, Mother):
    def child_property(self):
        print("Child has a bike")

# Creating object
c = Child()

c.father_property()
c.mother_property()
c.child_property()
