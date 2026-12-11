class Number:
    def __init__(self, value):
        self.value = value

    # Operator Overloading
    def __add__(self, other):
        return Number(self.value + other.value)


# Creating objects
n1 = Number(10)
n2 = Number(20)

# Adding objects
result = n1 + n2

print("First Number:", n1.value)
print("Second Number:", n2.value)
print("Sum:", result.value)
