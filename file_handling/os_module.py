import os

file_path = "file_handling\\print.txt"
if os.path.exists(file_path):
    print(f"The location {file_path} exists")
    if os.path.isdir(file_path):
        print("This is a directory")
    elif os.path.isfile(file_path):
        print("This is a file")

else:
    print("The location {file_path} does't exists.")
