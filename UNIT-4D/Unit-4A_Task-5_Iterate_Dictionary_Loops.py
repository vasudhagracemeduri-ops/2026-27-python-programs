# Creating a subject-marks dictionary
marks = {
    "Python": 90,
    "Maths": 85,
    "English": 80,
    "Science": 95
}

# Printing keys
print("Keys:")
for key in marks:
    print(key)

# Printing values
print("\nValues:")
for value in marks.values():
    print(value)

# Printing items
print("\nItems:")
for key, value in marks.items():
    print(key, ":", value)
