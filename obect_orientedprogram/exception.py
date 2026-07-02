#exception is such a good way to make code clean and output too 😂

try:
    number = int(input("Enter a number:"))
    print(1/number)

except ZeroDivisionError:
    print("The number can not be zero")

except TypeError:
    print("please enter number only !")

except Exception:
    print("Something went wrong !")

finally:
    print("Clean the code")