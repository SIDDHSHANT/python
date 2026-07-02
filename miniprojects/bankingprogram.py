def show_balance():
    print(f"Your balance is ${balance : .2f}")
def deposite():
    amount = float(input("Enter your diposite $: "))
    if amount <0:
        print("Invalid input ")
    else :
        return amount
def withdraw():
    amount = float(input("Enter your amount to withdrown $: "))
    if amount <0:
        print("invalid input of amount")
    elif amount > balance:
        print("insufficient  balance ")
    else:
        return amount

balance = 0
is_running = True

while is_running:

    print("Banking program ")

    print("1. Show Balance ")
    print("2. Diposite")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("choose the number btween 1-4 : ")

    if choice == "1":
        show_balance()
    elif choice== "2":  
        balance += deposite()
    elif choice == "3":
        balance -=withdraw()
    elif choice == "4":
        is_running = False
    else:
        print("Invalid input")

print("Thankyou ! Have a good day")