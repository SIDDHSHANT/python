import random
def spin_row():
    symbols= ['🍒' , '🍉' , '🍋' , '🔔' , '⭐']
    return [random.choice(symbols) for _ in range(3)]
     
def print_row(row):
    print("**************")
    print(" | ".join(row))
    print("**************")
def get_payout(row,bet):
    if row[0] == row[1] ==row[2]:
        if row[0] == '🍒':
            return bet*3
        if row[0] == '🍉':
            return bet*4
        if row[0] == '🍋':
            return bet*5
        if row[0] == '🔔':
            return bet*10
        if row[0] == '⭐':
            return bet*20
            
def main():
    pass
    balance = 100       
    print("*********************")
    print("Welcom to python slots")
    print("*********************")
    
    print("Symbols : 🍒  🍉  🍋  🔔  ⭐")

    print("*********************")  
    
    while balance>0:
        print(f"current balance is ${balance}")
        
        bet = input("Place your bet amount: ")
        bet = int(bet)
        if not bet.isdigit():
            print("Please input a valid number: ")
            continue
        elif bet > balance:
            print("insufficient balance ")
            continue
            
        elif bet <= 0:
            print("Input is not allowed")
            continue
        
        balance -= bet
        
        row=spin_row()
        print("Spinning....")
        print_row(row)
        if payout > 0:
            print(f"You won ${payout}")
        else:
            print("You lost this game")
            
        balance += payout
        
        play_again = input("Do you want to play again this game (Y/N):").upper()
        if play_again != 'Y':
            break
        
        print(f"Game over ! your final balance is {balance}")
        
        
        payout = get_payout(row,bet)
            
        
        
        
        
        
    
if __name__ == '__main__':
    main()