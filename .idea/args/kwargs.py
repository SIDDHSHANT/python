#here we can use both args and kwargs together:-
def print_specifications(*args,**kwargs):
    for arg in args:
        print(arg,end= " ")

    print( )

    print(f"{kwargs.get('CPU')} ,{kwargs.get('GPU')} ")

print_specifications(

                    "Mr.","Siddhartha","Singh",
                     CPU = "intel i5",
                     GPU = "4GB RTX 2050",
                     processor = "12th gen HX",
                     RAM = "12GB DDR6",
                     Charger = "135 watt Fast charging",
                     Laptop_Type = "Basic Gaming Laptop"
                     )