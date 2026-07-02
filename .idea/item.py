def print_specifications(**kwargs):
    for keys,values in kwargs.items():
        print(f"{keys }: { values}")

print_specifications(CPU = "intel i5",
                     GPU = "4GB RTX 2050",
                     processor = "12th gen HX",
                     RAM = "12GB DDR6",
                     Charger = "135 watt Fast charging",
                     Laptop_Type = "Basic Gaming Laptop"
                     )