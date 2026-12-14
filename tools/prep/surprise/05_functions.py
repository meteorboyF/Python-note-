SLUG = "prep-surprise-functions"
TITLE = "Functions & recursion"
INTRO = "Functions with parameters, default values, multiple returns and recursion."

PROGS = [
S("Min, max and average", "basic", "Write `stats(nums)` returning `(min, max, average)` without the built-ins `min`/`max`.",
  """
def stats(nums):
    lo = hi = nums[0]
    for n in nums:
        if n < lo:
            lo = n
        if n > hi:
            hi = n
    return lo, hi, sum(nums) / len(nums)

print(stats([4, 9, 1, 6]))   # (1, 9, 5.0)
""", """
assert stats([4, 9, 1, 6]) == (1, 9, 5.0)
assert stats([-3]) == (-3, -3, -3.0)
""", "Start both trackers at the first element (not 0, which fails for negatives). `return a, b, c` returns a tuple."),

S("Default parameter", "basic", "Write `greet(name, greeting=\"Hello\")` returning e.g. `\"Hello, Ada!\"`.",
  """
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ada"), greet("Bob", "Hi"))   # Hello, Ada! Hi, Bob!
""", """
assert greet("Ada") == "Hello, Ada!"
assert greet("Bob", "Hi") == "Hi, Bob!"
assert greet(greeting="Yo", name="Cy") == "Yo, Cy!"
""", "A parameter with a default can be left out. Defaults must come **after** the parameters without one."),

S("Recursive sum of digits", "basic", "Write `digit_sum(n)` **recursively**. `digit_sum(4721)` → 14.",
  """
def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)

print(digit_sum(4721))   # 14
""", """
assert digit_sum(4721) == 14
assert digit_sum(0) == 0 and digit_sum(9) == 9
""", "Base case: a single digit is its own sum. Recursive case: the last digit plus the digit sum of the rest."),

S("Recursive power", "basic", "Write `power(b, e)` recursively for e ≥ 0, without `**`.",
  """
def power(b, e):
    if e == 0:
        return 1
    return b * power(b, e - 1)

print(power(2, 10))   # 1024
""", """
assert power(2, 10) == 1024
assert power(5, 0) == 1
assert power(3, 4) == 81
""", "b^e = b · b^(e−1), and b⁰ = 1 is the base case that stops the recursion."),

S("Recursive Fibonacci with memo", "medium", "Write `fib(n)` recursively, fast enough for `fib(80)`. Use a dictionary as a memo.",
  """
memo = {}

def fib(n):
    if n < 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

print(fib(10), fib(80))   # 55 23416728348467685
""", """
assert [fib(i) for i in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
assert fib(80) == 23416728348467685
""", "Plain recursion recomputes the same values exponentially often. Storing each answer in `memo` makes every `fib(n)` computed once: O(n)."),

S("Apply a function to a list", "medium", "Write `apply_all(func, items)` returning a new list with `func` applied to each item (pass functions as arguments).",
  """
def apply_all(func, items):
    return [func(x) for x in items]

print(apply_all(lambda x: x * x, [1, 2, 3]))   # [1, 4, 9]
""", """
assert apply_all(lambda x: x * x, [1, 2, 3]) == [1, 4, 9]
assert apply_all(str.upper, ["a", "b"]) == ["A", "B"]
assert apply_all(len, []) == []
""", "Functions are values: you can pass `len`, `str.upper` or a lambda as an argument and call it inside."),

S("Count occurrences recursively", "medium", "Write `count(items, x)` recursively (no loops, no `.count`).",
  """
def count(items, x):
    if not items:
        return 0
    return (1 if items[0] == x else 0) + count(items[1:], x)

print(count([1, 2, 1, 3, 1], 1))   # 3
""", """
assert count([1, 2, 1, 3, 1], 1) == 3
assert count([], 5) == 0
assert count(list("banana"), "a") == 3
""", "Look at the first item, then recurse on the rest (`items[1:]`). An empty list is the base case."),

S("Variable number of arguments", "medium", "Write `average(*nums)` returning the average of any number of arguments, or 0 if none.",
  """
def average(*nums):
    if not nums:
        return 0
    return sum(nums) / len(nums)

print(average(2, 4, 9))   # 5.0
""", """
assert average(2, 4, 9) == 5.0
assert average() == 0
assert average(7) == 7.0
""", "`*nums` collects all positional arguments into a **tuple**."),

S("Binary search (recursive)", "hard", "Write `bsearch(nums, target, lo=0, hi=None)` on a sorted list, returning the index or -1, recursively.",
  """
def bsearch(nums, target, lo=0, hi=None):
    if hi is None:
        hi = len(nums) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        return bsearch(nums, target, mid + 1, hi)
    return bsearch(nums, target, lo, mid - 1)

print(bsearch([1, 3, 5, 7, 9, 11], 7))   # 3
""", """
xs = [1, 3, 5, 7, 9, 11]
assert bsearch(xs, 7) == 3 and bsearch(xs, 1) == 0 and bsearch(xs, 11) == 5
assert bsearch(xs, 4) == -1 and bsearch([], 1) == -1
""", "Compare with the middle element, then recurse into the half that can contain the target. `lo > hi` (an empty range) means it isn't there."),

S("Tower of Hanoi", "hard", "Write `hanoi(n, src, dst, via)` returning the list of moves `(from, to)` to move n disks.",
  """
def hanoi(n, src="A", dst="C", via="B"):
    if n == 0:
        return []
    return hanoi(n - 1, src, via, dst) + [(src, dst)] + hanoi(n - 1, via, dst, src)

print(hanoi(2))   # [('A', 'B'), ('A', 'C'), ('B', 'C')]
""", """
assert hanoi(2) == [("A", "B"), ("A", "C"), ("B", "C")]
assert len(hanoi(5)) == 31
assert hanoi(0) == []
""", "Move n−1 disks out of the way, move the biggest, then move the n−1 back on top: 2ⁿ − 1 moves in total."),
]
