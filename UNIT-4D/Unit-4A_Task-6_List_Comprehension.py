# Squares of numbers from 1 to 10
squares = [x**2 for x in range(1, 11)]

# Even numbers from 1 to 20
even_numbers = [x for x in range(1, 21) if x % 2 == 0]

# Displaying results
print("Squares of 1 to 10:", squares)
print("Even numbers:", even_numbers)
