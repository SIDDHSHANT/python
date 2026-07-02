
import math
def find_primes(start, end):
        primes = []
        for num in range(start, end + 1):
            if num < 2:
                continue
            is_prime = True
            for i in range(2, int(math.sqrt(num)) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                primes.append(num)
        return primes

start = int(input("Enter the starting point: "))
end = int(input("Enter the ending point: "))
print(find_primes(start, end))