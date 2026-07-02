import os
print_data = "I love mom!"
file_path= "file_handling//Siddh.html"

try:
    with open(file_path, "a") as file:
        file.write("\n"+print_data)
        print("The data has been inserted into file_path")

except Exception:
    print("The file already exixt")
