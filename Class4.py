"""Activity 1
def read_whole_number(prompt):
    #Return a whole number 0 or more, or None when nothing (or bad text) is typed.
    try:
        text = input(prompt).strip()
    except EOFError:
        return None
    if text == "":
        return None
    if not text.isdecimal() or len(text) > 1000:
        print("Please type a whole number like 153 (digits only, at most 1000 of them).")
        return None
    return int(text)


def is_armstrong(n):
    #Return (True or False, digit steps). One step = one digit taken off with % 10.
    d = len(str(n))
    total = 0
    steps = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total = total + digit ** d
        temp = temp // 10
        steps = steps + 1
    return total == n, steps


for n in [0, 1, 9, 10, 153, 154, 370, 371, 407, 9474]:
    ok, steps = is_armstrong(n)
    if ok:
        print(f"{n:>5} is an Armstrong number      digit steps = {steps}")
    else:
        print(f"{n:>5} is not an Armstrong number  digit steps = {steps}")

print()
n = read_whole_number("Type a whole number to check (or press Enter to finish): ")
if n is None:
    print("No number checked.")
else:
    ok, steps = is_armstrong(n)
    print(n, "is an Armstrong number:", ok, "  digit steps =", steps)"""

"""Activity 2
def read_whole_number(prompt):
    #Return a whole number 0 or more, or None when nothing (or bad text) is typed.
    try:
        text = input(prompt).strip()
    except EOFError:
        return None
    if text == "":
        return None
    if not text.isdecimal() or len(text) > 13 or int(text) > 10 ** 12:
        print("Please type a whole number from 0 to 1000000000000, for example 36.")
        return None
    return int(text)


def factors_brute(n):
    #Brute force: try every i from 1 to n. Makes n checks: O(n).
    found = []
    checks = 0
    for i in range(1, n + 1):
        checks = checks + 1
        if n % i == 0:
            found.append(i)
    return found, checks


def factors_pairs(n):
    #Try i only while i * i <= n; each factor i gives its partner n // i: O(sqrt n).
    small = []
    large = []
    checks = 0
    i = 1
    while i * i <= n:
        checks = checks + 1
        if n % i == 0:
            small.append(i)
            if i != n // i:
                large.append(n // i)
        i = i + 1
    large.reverse()
    return small + large, checks


for n in [36, 97, 100]:
    found, checks = factors_pairs(n)
    print(n, "has", len(found), "factors:", found)
    print("   checks: pairs", checks, "  brute force", factors_brute(n)[1])
print()
big = 1000000
print("n =", big, ": pairs", factors_pairs(big)[1], "checks, brute force", factors_brute(big)[1], "checks")

print()
n = read_whole_number("Type a whole number 1 or more (or press Enter to finish): ")
if n is None:
    print("No number checked.")
elif n == 0:
    print("0 has no list of factors: every number divides 0. Type 1 or more.")
else:
    found, checks = factors_pairs(n)
    print(n, "has", len(found), "factors:", found, "  checks:", checks)"""

#Activity 3
# DSCM4L4 Activity 3: Roman Numerals to Integer - Roman numerals to whole numbers (complete program)
# How to run: python3 roman_to_int.py, or paste the whole file into one Google Colab
#   cell and press Run. Type a Roman numeral, or just press Enter to see the demo only.
# Rule: add each letter's value, but if a letter is smaller than the letter after it,
# subtract it instead (IV = -1 + 5 = 4, XC = -10 + 100 = 90).

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(text):
    """Return (value, steps), or (None, 0) for empty text or a letter that is not Roman."""
    text = text.strip().upper()
    if text == "":
        return None, 0
    for letter in text:
        if letter not in VALUES:
            return None, 0
    total = 0
    steps = 0
    for i in range(len(text)):
        value = VALUES[text[i]]
        if i + 1 < len(text) and value < VALUES[text[i + 1]]:
            total = total - value
        else:
            total = total + value
        steps = steps + 1
    return total, steps


def show(text):
    value, steps = roman_to_int(text)
    if value is None:
        print(f"  '{text}' is not a Roman numeral (use only I V X L C D M)")
    else:
        print(f"{text:>10} = {value:<5} steps = {steps}")


for numeral in ["III", "IX", "LVIII", "LXXVII", "MCMXCIV", "xiv"]:
    show(numeral)

print()
try:
    typed = input("Type a Roman numeral (or press Enter to finish): ").strip()
except EOFError:
    typed = ""
if typed == "":
    print("No numeral checked.")
else:
    show(typed)