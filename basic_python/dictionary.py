capitals= {"India":"New Delhi",
          "USA":"Washington D.C.",
          "Pakistan":"Ishlamabad",
          "China":"Bejing",
          "Russia":"Moscow",
          "Japan":"Tokyo"}
'''print(capitals.get("Japan"))

if capitals.get("Germany"):
    print("This country  exists in list.")
else:
    print("This country does'nt exist in list.")'''
print(capitals.update({"Germany":"Berlin"}))
print(capitals.get("Germany"))
print(capitals)

print(" ")
'''keys=capitals.keys()
print(keys)'''

keys = capitals.keys()

for key in capitals.keys():
    print(key)

print(" ")
values=capitals.values()
print(values)

print(" ")
for values in capitals.values():
    print(values)