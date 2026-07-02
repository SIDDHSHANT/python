Item={
    "Electric Bulb":150.0,
    "Tube light":500.0,
     "Switch":25.0,
      "Socket":50.0,
       "Electric wire":700.0,
        "Plug top":30.0,

}

cart=[]
Total=0

print("==========main menu==========")
for key,value in Item.items():
    print(f"{key:20}:₹{value:.2f}")




while True:
    list= input("Select item to buy (q to quit):")
    if list.lower()=="q":
        break
    elif Item.get(list) is not None:
        cart.append(list)
print("==============Your Order===============")
for list in cart:
    print(list)

for list in cart:
    Total+=Item.get(list)

print(f"Your total coast will be {Total}")