"""Activity 1
def linear_search(items, target):
    checks = 0
    for i in range(len(items)):
        checks = checks + 1
        if items[i] == target:
            return i, checks
    return -1, checks

def report(checks, low, mid,high, value):
    print("check", checks, "low", low, "mid", mid, "high", high, "value", value)

def binary_search(items, target, show=False):
    low=0
    high=len(items)-1
    checks = 0
    while low <= high:
        mid=(low+high)//2
        checks = checks + 1
        if show:
            report(checks, low, mid, high, items[mid])
        if items[mid]==target:
            return mid, checks
        elif items[mid]<target:
            low=mid+1
        else:
            high=mid-1
    return -1, checks

scores=[1,3,5,7,9,11,13,15,17]
print("Sorted list:", scores, "n=", len(scores))
present=int(input("Enter a number to search for which is in the list: "))
absent=int(input("Enter a number to search for which is not in the list: "))
for target in [present, absent]:
    print()
    print("Binary search for", target)
    index, checks = binary_search(scores, target,True)
    if index != -1:
        print("Found at index", index, "after", checks, "checks")
    else:
        print("Not found after", checks, "checks")

print()
print("Worst case: search for a number bigger than every item")
for n in [9,100,1000,10000,100000]:
    items=list(range(n))
    checks=binary_search(items, n)[1]
    print("n=", n, "checks=", checks)"""

"""Activity 2
# DSCM4L3 Activity 2: Recursion in Action (complete program)
# How to run: python3 recursion_in_action.py, or paste the whole file into one
#   Google Colab cell and press Run. No other files and no installs are needed.
# countdown calls itself with num - 1 until num is 0. We count every call and the
# deepest point of the call stack (how many calls are waiting at the same time).
import sys


def countdown(num, depth, show):

    if show:
        print("  " * depth + "countdown(" + str(num) + ")   depth", depth)
    if num <= 0:
        return 1, depth
    calls, deepest = countdown(num - 1, depth + 1, show)
    return calls + 1, deepest


def countdown_loop(num):
    steps = 0
    while num >= 0:
        steps = steps + 1
        num = num - 1
    return steps


start = int(input("Count down from which number? "))
print("Trace of countdown(" + str(start) + "):")
calls, deepest = countdown(start, 1, True)
print("calls =", calls, "  deepest depth =", deepest)
print()
print("     n | recursive calls | deepest depth | loop steps")
for n in [10, 100, 500]:
    calls, deepest = countdown(n, 1, False)
    print(f"{n:>6} | {calls:>15} | {deepest:>13} | {countdown_loop(n):>10}")
print()
print("Python's limit on waiting calls here:", sys.getrecursionlimit())
try:
    calls, deepest = countdown(5000, 1, False)
    print("countdown(5000) finished:", calls, "calls")
except RecursionError:
    print("countdown(5000) -> RecursionError: the call stack is full")
print("countdown_loop(5000) ->", countdown_loop(5000), "steps (a loop needs no stack)")
"""