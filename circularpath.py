n = int(input())

def isprime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def rotate(n):
    c = len(str(n))
    return (n % 10) * (10 ** (c - 1)) + (n // 10)

def circular_prime(n):
    c = len(str(n))

    for i in range(c):
        if not isprime(n):
            return False
        n = rotate(n)

    return True

if circular_prime(n):
    print("Circular Prime")
else:
    print("No")
