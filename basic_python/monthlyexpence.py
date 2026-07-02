def check_balance():
    print(f"Your balance is ${balance:.2f}")

def deposite():
    amount = float(input("Enter the amount to deposite $: "))
    if amount < 0:
        print("Invalid input")
    else:
        return amount
 

def buy():
    amount = float(input("Enter your amount to withdraw: "))
    if amount < 0 :
        print("Invalid input")
        return 0
    elif amount > balance:
        print("insufficient balance")
        return 0
    else:
        return amount
balance = 0
is_running = True


while is_running :
    print("--------------------------------")
    print("---Monthly expence program-----\n")
    print("1. Check Balance")
    print("2. Deposite Money")
    print("3. Buy Something")
    print("4. Exit")
    
    print("=================================")
    
    choice = input("Enter the number between 1-4 to perform task :")
    
    print("-----------------------\n")
    if choice == "1":
        check_balance()
        
    elif choice == "2":
        balance+=deposite()
        
    elif choice == "3":
        balance-=buy()
        
    elif choice == "4":
        is_running = False
        
    else:
        print("invalid input")
            
            
print("Thankyou! Have a good day")
        
    
    
    
    
    
    
