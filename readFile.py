# This program reads a file and writes a modified version to a new file

def modify_content(content):
    """Example modification: convert text to uppercase"""
    return content.upper()

# Error Handling Lab 
try:
    # Ask user for filename
    filename = input("Enter the name of the file to read: ")

    # Open and read file
    with open(filename, "r") as file:
        content = file.read()

    # Modify the content
    modified_content = modify_content(content)

    # Write modified content to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"File modified successfully! New file saved as: {new_filename}")

except FileNotFoundError:
    print("Error: The file does not exist. Please check the filename and try again.")
except PermissionError:
    print("Error: You do not have permission to read/write this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
