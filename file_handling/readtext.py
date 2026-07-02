#This is read method of text :-
file_path = "file_handling/output.txt"

with open(file_path,"r") as file:
    content = file.read()
    print(content)