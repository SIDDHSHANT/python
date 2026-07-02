vegitables=[]
fruits=[]
meats=[]

while True:
    veg=input("Enter the name of the vegitable to buy(q to quit):")
    if veg.lower() == "q":
        break
    else :
        vegitables.append(veg)

while True:
    fruit=input("Enter the name of the fruits to buy(q to quit):")
    if fruit.lower() == "q":
        break
    else :
        fruits.append(fruit)

while True:
    meat=input("Enter the name of the meats to buy(q to quit):")
    if meat.lower() == "q":
        break
    else :
        meats.append(meat)
        
groceries=[vegitables,fruits,meats]

'''print(groceries)'''
 
print("-------YOUR SHOPPING LIST--------")
for collection in groceries:
    for food in  collection:
        print(food,end=" ")
    print()