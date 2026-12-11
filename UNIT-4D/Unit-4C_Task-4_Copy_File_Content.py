# Opening source file in read mode
file1 = open("sample.txt", "r")

# Reading content
content = file1.read()

# Opening destination file in write mode
file2 = open("copy.txt", "w")

# Writing content into copy.txt
file2.write(content)

# Closing files
file1.close()
file2.close()

print("File copied successfully")
