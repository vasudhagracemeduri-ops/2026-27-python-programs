# Creating a dictionary
student = {
    "name": "Rahul",
    "age": 18,
    "course": "B.Tech"
}

# Displaying keys
print("Keys:", student.keys())

# Displaying values
print("Values:", student.values())

# Displaying items
print("Items:", student.items())

# Using get()
print("Name:", student.get("name"))

# Using update()
student.update({"age": 20})
print("After Update:", student)

# Using pop()
student.pop("course")
print("After Pop:", student)
