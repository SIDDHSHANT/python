import csv
import json
import os
data = [["Name","Age" ,"Job"],
        ["Armin",26,"Webdev"],
        ["Rohan",25,"Script_writer"],
        ["Naruto",26,"Celibrity"]]

data_loc = "file_handling//output.CSV"

try:
    with open(data_loc, "w" ,newline = "") as file:
        writer = csv.writer(file)
        for row in data:
            writer.writerow(row)

        print("The file has been updated !")
        
except Exception :
    print("Need to check up! ")
