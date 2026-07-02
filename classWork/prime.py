def prime(n):
    if n==1:
        print("Not a prime number or composite number")
        
    for i in range(2,n):
        if n%i==0:
            print(f"{n} is not prime")
            break


        else:
            print(f"{n} is a  prime number")
            break


def main():
    n = int(input("Enter a number :"))
    print(prime(n))

if __name__ == '__main__':
    main()