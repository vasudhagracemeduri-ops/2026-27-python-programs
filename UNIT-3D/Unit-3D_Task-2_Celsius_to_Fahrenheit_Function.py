# Function to convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# Taking input from user
c = float(input("Enter temperature in Celsius: "))

# Calling the function
result = celsius_to_fahrenheit(c)

# Displaying result
print("Temperature in Fahrenheit:", result)
