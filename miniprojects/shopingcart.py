foods=[]
prices=[]
total=0

while True :
    food=input("Add food in your cart to buy (press q to quit):")
    if food.lower() == "q":
        break
    else:
        price=float(input(f"Enter the price of { food} :₹"))
        foods.append(food)
        prices.append(price)

print("-------YOUR CART--------")
for food in foods:
    print(food,end=" ")
print(" \n")
for price in prices:
    total +=total

print(f"Your total price is ₹{price} ")