def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

print("\nPrimes below 50: ", end="")
for i in range(2, 50):
    if is_prime(i):
        print(i, end=" ")
print()

prime_count_100 = 0
for i in range(2, 100):
    if is_prime(i):
        prime_count_100 += 1
print(f"Number of primes below 100: {prime_count_100}")

def goldbach(n):
    for p in range(2, n):
        if is_prime(p):
            q = n - p
            if is_prime(q):
                return (p, q)
    return None

for num in range(4, 31, 2):
    result = goldbach(num)
    if result is not None:
        p, q = result
        print(f"{num} = {p} + {q}")
    else:
        print(f"{num} has no Goldbach pair")

conjecture_holds = True
for num in range(4, 10001, 2):
    if goldbach(num) is None:
        conjecture_holds = False
        break

print(f"Goldbach holds for every even number from 4 to 10000: {conjecture_holds}\n")