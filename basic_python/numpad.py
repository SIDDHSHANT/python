num_pad=((1, 2, 3),
         (4, 5, 6),
         (7, 8, 9),
         ("*",0,"#"))

for value in num_pad:
    for element in value:
        print(element,end=" ")
    print()