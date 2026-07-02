name=input("Enter your name:")
if len(name)<=12 and name.find(" ")==-1 and name.isdigit == -1 :
    print("Your are valid for this application form")

else:
    print("you are not eligible candidate")
