# Function to calculate area and perimeter
def rectangle(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter

# Taking input from user
l = int(input("Enter length: "))
b = int(input("Enter breadth: "))

# Calling the function
area, perimeter = rectangle(l, b)

# Displaying results
print("Area of rectangle:", area)
print("Perimeter of rectangle:", perimeter)
