operator=input("Enter the operator to parform the calculation(+,-,*,/): ")

a=float(input("Enter the first number:"))

b=float(input("Enter the second number:"))

if operator=="+" :
    result=a+b
    print(result)

if operator=="-" :
    result=a-b
    print(result)

if operator=="*" :
    result=a*b
    print(result)

if operator=="/" :
    result=a/b
    print(result)