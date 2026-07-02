menu={"Popcorn":15.0,
       "Eggs":14.0,
       "Milk":25.2,
       "Potato":20.0,
       "Banana":60.5,
       "Maggi ":15.4}

cart=[]
total=0

print("-----------item menu------------")
for key, value in menu.items():
    print(f"{key:10}:₹{value:.2f}")

print("-----------Your orader-----------")

while True:
    food= input("Select food from menu(select q for quit):")
    if food.lower() =="q":
        break
    elif menu.get(food) is not None:
        cart.append(food)


for food in cart:
    total+=menu.get(food)

    print(food,end=" ")

print()
print(f"Total is ₹{total:.2f}") 