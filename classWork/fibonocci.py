def feb(n):
    series = []
    a,b = 0,1
    for i in range(n):
        series.append(a)
        a,b = b,a+b

    return series

n = int(input("Enter a number to get a :"))
print(feb(n))