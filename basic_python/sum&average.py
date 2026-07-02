number = []
is_running = True
result = 0
count = 0
while is_running:
    num = int(input("Enter number to add, press 0 to quit: "))
    if num > 0:
        number.append(num)

    if num == 0:
        is_running = False

for i in number:
    result += i
    avr = result / len(number)


print(number)
print(f"The sum of all number is",result)
print(f"The average number of all given number is", avr)
