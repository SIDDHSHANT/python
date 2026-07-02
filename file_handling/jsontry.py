import json
import os

Employee = {"name " : "Aman",
            "Position" : "CEO",
            "scallary" : "70000" }

file_path = "file_handling//dictionary.json"

with open (file_path,"w") as file :
    json.dump(Employee,file,indent = "   ")
    print("File has been created !") 