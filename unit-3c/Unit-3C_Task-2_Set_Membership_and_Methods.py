# Creating a set
my_set = {10, 20, 30, 40}

print("Original Set:", my_set)

# Membership testing
print("Is 20 present?", 20 in my_set)
print("Is 50 present?", 50 in my_set)

# Add operation
my_set.add(50)
print("After add:", my_set)

# Remove operation
my_set.remove(20)
print("After remove:", my_set)

# Discard operation
my_set.discard(60)
print("After discard:", my_set)
