# Creating a nested dictionary
students = {
    1: {"name": "Rahul", "marks": 85},
    2: {"name": "Priya", "marks": 90},
    3: {"name": "John", "marks": 78}
}

# Printing student names and marks
print("Student Details:")

for roll_no, details in students.items():
    print("Name:", details["name"])
    print("Marks:", details["marks"])
