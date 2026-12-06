"""Activity 1 Palindrome Numbers
def reverse_number(n):
    reversed_number = 0
    steps = 0   
    while n > 0:
        digit = n % 10
        reversed_number = reversed_number * 10 + digit
        n = n // 10
        steps += 1
    return reversed_number, steps

def is_palindrome(n):
    if n<0:
        return False
    return n == reverse_number(n)[0]

def report(number):
    if number<0:
        print(f"{number} is not a palindrome number (negative numbers are not palindromes).")
        return
    rev, steps= reverse_number(number)
    word="is" if is_palindrome(number) else "is not"
    print(number, "reversed is", rev, "after", steps, "digit steps,", number, word, "a palindrome.")

for number in [121,12321,120,7,0,-121]:
    report(number)

print()

try:
    text= input("Type a whole number to check (or press Enter to finish): ").strip()
except EOFError:
    text = ""
if text == "":
    print("No number typed: demo only")
else:
    try:
        report(int(text))
    except ValueError:
        print(repr(text), "is not a whole number (type digits only).")"""
"""Activity 2 HCF Numbers"""
def hcf_brute(first, second):
    steps=0
    for candidate in range(min(first,second), 0, -1):
        steps += 1
        if first % candidate == 0 and second % candidate == 0:
            return candidate, steps
    return max(first, second), steps

def hcf_euclid(first, second):
    steps = 0
    while second != 0:
        first, second = second, first % second
        steps += 1
    return first, steps

def compare(first, second):
    g,e_steps= hcf_euclid(first, second)
    g_brute, b_steps= hcf_brute(first, second)
    print(f"HCF of {first} and {second} is {g} (Euclid steps = {e_steps}, Brute steps = {b_steps})")

for first, second in [(48, 18), (101, 10), (270, 192)]:
    compare(first, second)

print()
try:
    text= input("Type two whole numbers separated by a space to check (or press Enter to finish): ").strip()
except EOFError:
    text = ""
parts = text.split()
if not parts:
    print("No numbers typed: demo only")
else:
    try:
        first, second= int(parts[0]), int(parts[1])
        if len(parts) != 2 or first < 0 or second < 0 or first==second==0:
            print("Please type exactly 2 whole numbers, 0 or more, not both 0")
        else:
            compare(first, second)
    except (ValueError, IndexError):
        print("Please type exactly 2 whole numbers, 0 or more, not both 0")