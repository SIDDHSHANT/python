import random
options = ("Rock","Paper","Scissor")

playing = True

while playing:
    player = None
    computer = random.choice(options)
    while player not in options:
        player = input("Enter a choice (Rock,Paper,scissor) :")
        
        print(f"player = {player}")
        print(f"Computer = {computer}")
        
        if player == computer:
            print("its a tie!")
            
        elif player == "Rock" and computer == "scissor":
            print("You win!")
            
        elif player == "Scissor" and computer == "Paper":
            print("You win")
        
        elif player == "Paper" and computer == "Rock":
            print("You win!")
            
        else :
            print("You lose !")
            
        if not input("Play again? (y/n) ").lower() == "y":
            playing = False
            
    print("Thanks for playing!")
                 
