percentages = {"Rohan" : "75",
              "Mohan" :" 73",
              "Ritu" : "65",
              "Poonam" :"89"}

name = input("Enter the name of the student to find the percentege :")
if name in percentages :
    print(f"{name}'s percentege is {percentages[name]}")

else:
    print(f"The {name } not found in the list:")