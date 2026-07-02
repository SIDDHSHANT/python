def print_address(**kwargs):
    for key,value in kwargs.items():
        print(f"{ key }: { value }")

print_address(villege = "khara",
        post = "piaprgoan",
        district = "sultanpur",
        state = "U.P.",
        country = "India")