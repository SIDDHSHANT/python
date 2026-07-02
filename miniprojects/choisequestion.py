questions=("Which is the largest continent of the world?:",
           "The emaginary line that devides the earth into Northern and Southern Hemispheres is called ?:",
           "which gas is most aboundent in the earth's atmosphere ?:",
           "The study of Weather and climet is called ?:",
           "Which ocian is the deepest in the world ?:")

options=(("A. Africa ","B. Europe","C. Asia","D. Australia"),
         ("A. tropic of cancer","B. Equator","C. Prime Meridian","D. Arctic circle"),
         ("A. Oxygen ","B. Carbon dioxide","C.Nitrogen ","D. Hydrogen"),
         ("A. Geology ","B. Oceanography","C. Meteorology","D. Ecology"),
         ("A. Atlantic Ocean","B. Indian Ocean","C. Arctic Ocean","D. Pacific Ocean"))





answers=("C","B","C","C","D")
Guesses=[]
score=0
question_num=0

for question in questions:
    print("-------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess=input("Enter A , B, C ,D for correct option:").upper()
    Guesses.append(guess)

    if guess == answers[question_num]:
            print("correct")
            score +=1

    else:
            print("Incorrect")
            print(f"{answers[question_num]} is correct option")


    question_num+=1
    print("")
    

print("-------Quiz Summary-------")
print("Answers: ",end="")
for answer in answers:
    print(answer,end=" ")
print("\n")
print("Guesses: ",end="")   
for guess in Guesses:
    print(guess,end=" ")

print("\n")
print(f"Your score is {score} / {len(questions)}")


