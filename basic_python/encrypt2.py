import random
import string

chars = ("" + string.punctuation + string.digits + string.ascii_letters)
chars = list(chars)
key = chars.copy()

random.shuffle(key)

#Encryption
flat_text = input("Enter your massege to encrypt:")
cipher_text = ""

for letter in flat_text:
    index = chars.index(letter)
    cipher_text+=key[index]

print(f"Origenal Message {flat_text}")
print(f"Encrypted message {cipher_text}")

#decryption

cipher_text = input("Enter your encrypted message :")
flat_text = ""

for letter in cipher_text:
    index = chars.index(letter)
    flat_text +=chars [index]

print(f"Origenal Message {cipher_text}")
print(f"Encrypted message {flat_text}")