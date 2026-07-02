principle=0
time=0
rate=0
while principle<=0:
    principle= float(input("Enter the principle money:"))
    if principle<=0:
        print("Principle can not be zero")
       

while rate<=0:
    rate= float(input("Enter the rate:"))
    if rate<=0:
        print("Principle can not be zero")
        

while time<=0:
    time= float(input("Enter the time:"))
    if time<=0:
        print("Principle can not be zero")
        

total = principle*(pow(1+rate/100,time))

print(f"the final amount is {total}")