note = input("Write your note: ")   # Get user input for note

with open("my_notes.txt", "a") as file: # Open file in append mode
    file.write(note + "\n") # Write note to file with a newline

print("Note saved successfully")