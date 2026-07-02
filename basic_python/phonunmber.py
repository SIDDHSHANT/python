#these are keyword arguements:-
def phone_number(country,pin_code,first,last):
    return(f"My number is : {country}-{pin_code}-{first}-{last}")

contact_number = phone_number("+91","228121","23","46")
print(contact_number)