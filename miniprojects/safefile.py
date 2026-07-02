import random
import string



chars = (""+string.punctuation + string.digits + string.ascii_letters)
chars = list(chars)
key = chars.copy()
random.shuffle(key)

#encryption
flat_text = input("enter your message to encrypt :")
cipher_text = ""

for letter in flat_text:
        index = chars.index(letter)
        cipher_text += key[index]

print(f"oregional message : {flat_text}")
print(f"encrypted message : { cipher_text}")

#decryption
cipher_text = input("enter your encrypted text: ")
flat_text = ""

for letter in cipher_text:
        index = key.index(letter)
        flat_text += chars[index]

print(f"decrypted message:{flat_text} ")