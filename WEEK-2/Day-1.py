#Strings & File Handling in Python#
text = "HEyy HEyy"

print(text.upper()) # Converts to uppercase
print(text.lower()) # Converts to lowercase
print(text.title()) # Converts to title case
print(len(text))   # Length of the string

#-----------------------------------------------#

name = "john"
role = "Developer"

print(name + " is an " + role)  # String concatenation

print(f"{name} is an {role}")   # Formatted string

#-----------------------------------------------#
# File Handling in Python #

#(Writing To file)
file = open("notes.txt", "w")        # Open file in write mode
file.write("Learning Python fun!")   # Write to file
file.close()                         # Close the file

#(Reading into file)
file = open("notes.txt", "r")   # Open file in read mode
content = file.read()           # Read file content
print(content)                  # Print file content
file.close()                    # Close the file

# Using 'with' statement for file handling
with open("notes.txt", "r") as file:  # Using 'with' to handle file
    print(file.read())