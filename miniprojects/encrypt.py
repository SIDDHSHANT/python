import random
import string
chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

random.shuffle(key)

#Encrypt
flat_text  = input("Enter your massege to encrypt:")
cipher_text = ""

for letter in flat_text :
    index = chars.index(letter)
    cipher_text+=key[index]

print(f"Oregional massege {flat_text}")
print(f"Encrtpted messege {cipher_text}")

#decrypt
cipher_text  = input("Enter your massege to encrypt:")
flat_text = " "

for letter in cipher_text :
    index = key.index(letter)
    flat_text += chars[index]


print(f"Encrtpted messege {cipher_text}")
print(f"Oregional massege {flat_text}")


