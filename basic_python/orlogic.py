num=int(input("Enter the number between 1-10:"))
while num<1 or num>10:
    print("Number is not valid take number between 1 to 10 only")
    num=int(input("Enter the number between 1-10:"))

print(f"Your number is {num}")
