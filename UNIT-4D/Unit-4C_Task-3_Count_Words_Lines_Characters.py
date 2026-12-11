# Opening the file in read mode
file = open("sample.txt", "r")

# Reading file content
content = file.read()

# Counting lines, words and characters
lines = content.splitlines()
words = content.split()
characters = len(content)

# Displaying results
print("Number of lines:", len(lines))
print("Number of words:", len(words))
print("Number of characters:", characters)

# Closing the file
file.close()
