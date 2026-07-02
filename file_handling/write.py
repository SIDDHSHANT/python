import os
#plane_text = "I like Supercars!"
plane_text = "This is a new line method!"

file_path = "file_handling/output.txt"

try:
    with open(file_path,"a") as file:
        file.write( "\n"+plane_text)
        print(f"The file '{file_path}' was created!")
except FileExistsError:
    print("The file already exists")
