row = input("Enter number of rows: ")
for i in range (int(row)):
    for j in range(i + 1):
        print("*", end=" ")
    print("")