# Creating two dictionaries
dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

# Creating a copy of the first dictionary
merged_dict = dict1.copy()

# Merging dictionaries using update()
merged_dict.update(dict2)

# Displaying results
print("Original Dictionary 1:", dict1)
print("Original Dictionary 2:", dict2)
print("Merged Dictionary:", merged_dict)
