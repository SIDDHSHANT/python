import json
file_path = "file_handling/dictionary.json"

try:

    with open(file_path,"r") as file:
        content  = json.load(file)
        print(content)

except Exception :
    print("Something Went Wrong !")