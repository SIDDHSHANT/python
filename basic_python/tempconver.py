unit=input("enter the unit of the temperatre celsious or fahrenheit?(c/f)")
temperature=float(input(f"Enter the value of temperatre in {unit}:"))
if unit=="c":
    f=(temperature*1.8)+32
    print(f"The value of temperature in fahrenheit ={f} ")

elif unit=="f":
    c=(temperature-32)*5/9

    print(f"The value of temperature in celsious ={round(c,2)} ")

else:
    print(f"{unit} is ivalid value fot the unit of temperature")

