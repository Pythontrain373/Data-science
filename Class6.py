#Activity 1
"""def is_prime(n):
    checks = 0
    if n < 2:
        return False, checks
    i = 2
    while i * i <= n:
        checks = checks + 1
        if n % i == 0:
            return False, checks
        i = i + 1
    return True, checks


def brute_force_checks(n):
    checks = 0
    for i in range(2, n):
        checks = checks + 1
        if n % i == 0:
            break
    return checks


text = input("Type a whole number to test: ").strip()
if text.isdecimal() and len(text) <= 13 and int(text) <= 10 ** 12:
    prime, checks = is_prime(int(text))
    if prime:
        print(text, "is a prime number (", checks, "checks )")
    else:
        print(text, "is not a prime number (", checks, "checks )")
else:
    print("Please type a whole number from 0 to 1000000000000, for example 97.")
print()
print("        n  prime?  checks up to sqrt(n)  checks brute force")
for n in [1, 2, 9, 97, 100, 7919, 1000003]:
    prime, checks = is_prime(n)
    print(f"{n:>9}  {str(prime):<6}  {checks:>20}  {brute_force_checks(n):>18}")"""
#Activity 2
def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False
    crossings = 0
    prime = 2
    while prime * prime <= n:
        if is_prime[prime]:
            for multiple in range(prime * prime, n + 1, prime):
                is_prime[multiple] = False
                crossings = crossings + 1
        prime = prime + 1
    primes = []
    for k in range(2, n + 1):
        if is_prime[k]:
            primes.append(k)
    return primes, crossings


def reverse_number(n):
    """Reverse the digits of n with % 10 and // 10. Returns (reversed number, digit steps)."""
    rev, steps = 0, 0
    while n > 0:
        rev = rev * 10 + n % 10
        n = n // 10
        steps = steps + 1
    return rev, steps


print("Primes up to 30:", sieve(30)[0])
print()
print("        n   primes   crossings   crossings per number")
for n in [10 ** 4, 10 ** 5, 10 ** 6]:
    primes, crossings = sieve(n)
    print(f"{n:>9} {len(primes):>8} {crossings:>11} {crossings / n:>22.3f}")
print()

limit=3000
text=input("Find the palindromic primes up to (type 3000): ").strip()
if text.isdecimal() and len(text) <= 6 and int(text) >= 2:
    limit = int(text)
primes, steps = sieve(limit)
palindromes = []
for prime in primes:
    rev, digit_steps = reverse_number(prime)
    steps = steps + digit_steps
    if rev == prime:
        palindromes.append(prime)
print("Palindromic primes up to", limit, ":", palindromes)
print("How many:", len(palindromes), "  Steps (crossings + digit steps):", steps)
print("Brute force would divide every number by 1..num:", limit * (limit + 1) // 2, "divisions")