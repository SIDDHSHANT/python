import csv
file_path = "file_handling/output.CSV"

try:

    with open(file_path,"r") as file:
        content  = csv.reader(file)
        for line in content:
            print(line)

except Exception :
    print("Something Went Wrong !")