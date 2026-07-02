weight=float(input("Enter the amount of weight:"))
unit=input("take weight in kg or pound?(kg/l)")

if unit=="kg":
    weight=weight*2.205

elif unit=="l":
    weight=weight/2.205

print(f"The amount if weight is in {unit} is : {weight}")