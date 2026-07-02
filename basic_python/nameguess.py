import random
Lower=1
upper=100
answer=random.randint(Lower,upper)
guesses=0
is_running=True

while is_running:
    guess=input(f"Enter a number between {Lower} to {upper}: ")
    if guess.isdigit():
        guess=int(guess)
        guesses+=1

        if guess<Lower or guess>upper:
            print(f"Please enter a number between {Lower} to {upper}: ")

        elif guess<answer:
            print("Number is to little! Try again")

        elif guess>answer:
            print("Number is too high ! try again")

        else:
            print(f"Correct! The right option is {answer}")
            print(f"The number of guesses is {guesses}")
            is_running = False
        



    else:
        print("invalid guess")
        print(f"Please enter a number between {Lower} to {upper}: ")

