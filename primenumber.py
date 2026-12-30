import math

n = int(input("Enter a number: "))

if n <= 1:
    print("Not prime")
else:
    is_prime = all(n % i != 0 for i in range(2, math.isqrt(n) + 1))
    print("Prime" if is_prime else "Not prime")