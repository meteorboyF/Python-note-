SLUG = "prep-surprise-basics"
TITLE = "Loops & numbers"
INTRO = "Classic short programs built from loops, conditions and arithmetic: the most likely 5-mark surprise."

PROGS = [
S("Sum of digits", "basic", "Write `digit_sum(n)` that returns the sum of the digits of a non-negative integer. `digit_sum(4721)` → 14.",
  """
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

print(digit_sum(4721))   # 14
""", """
assert digit_sum(4721) == 14
assert digit_sum(0) == 0
assert digit_sum(9) == 9
assert digit_sum(1000001) == 2
""", "`n % 10` is the last digit, and `n //= 10` chops it off. Repeat until nothing is left. (One-liner: `sum(int(d) for d in str(n))`.)"),

S("Prime check", "basic", "Write `is_prime(n)` that returns True if n is prime. 0 and 1 are not prime.",
  """
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

print(is_prime(29), is_prime(21))   # True False
""", """
assert [n for n in range(30) if is_prime(n)] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert is_prime(97) and not is_prime(1) and not is_prime(0) and not is_prime(91)
""", "You only need to try divisors up to √n: if n = a·b, one of a and b is at most √n. `d * d <= n` avoids floats. Return False at the first divisor found."),

S("Factorial with a loop", "basic", "Write `factorial(n)` using a loop (not recursion). `factorial(5)` → 120, `factorial(0)` → 1.",
  """
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(factorial(5))   # 120
""", """
assert factorial(0) == 1 and factorial(1) == 1
assert factorial(5) == 120
assert factorial(10) == 3628800
""", "A **product** accumulator starts at 1 (not 0). `range(2, n + 1)` includes n, and for n = 0 or 1 the loop simply doesn't run."),

S("Fibonacci list", "basic", "Write `fib_list(n)` that returns the first n Fibonacci numbers. `fib_list(7)` → `[0, 1, 1, 2, 3, 5, 8]`.",
  """
def fib_list(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

print(fib_list(7))   # [0, 1, 1, 2, 3, 5, 8]
""", """
assert fib_list(0) == []
assert fib_list(1) == [0]
assert fib_list(7) == [0, 1, 1, 2, 3, 5, 8]
assert fib_list(12)[-1] == 89
""", "Keep the last two numbers and update them together with `a, b = b, a + b`: the right side is computed before either name changes."),

S("Reverse a number", "basic", "Write `reverse_number(n)` for a non-negative int. `reverse_number(1230)` → 321.",
  """
def reverse_number(n):
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return rev

print(reverse_number(1230))   # 321
""", """
assert reverse_number(1230) == 321
assert reverse_number(5) == 5
assert reverse_number(0) == 0
assert reverse_number(9876) == 6789
""", "Shift what you have one place left (`rev * 10`) and add the next last digit. Trailing zeros of the input vanish automatically."),

S("Count even and odd", "basic", "Write `count_even_odd(nums)` that returns `(evens, odds)`. `count_even_odd([1, 2, 3, 4, 6])` → `(3, 2)`.",
  """
def count_even_odd(nums):
    evens = odds = 0
    for n in nums:
        if n % 2 == 0:
            evens += 1
        else:
            odds += 1
    return evens, odds

print(count_even_odd([1, 2, 3, 4, 6]))   # (3, 2)
""", """
assert count_even_odd([1, 2, 3, 4, 6]) == (3, 2)
assert count_even_odd([]) == (0, 0)
assert count_even_odd([-3, -2, 0]) == (2, 1)
""", "Two counters and one `if/else`. Returning `evens, odds` returns a **tuple**. Negative numbers work too, because `-3 % 2 == 1` in Python."),

S("GCD and LCM", "medium", "Write `gcd(a, b)` with Euclid's algorithm (no `math`) and `lcm(a, b)`. `gcd(48, 18)` → 6, `lcm(4, 6)` → 12.",
  """
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

print(gcd(48, 18), lcm(4, 6))   # 6 12
""", """
assert gcd(48, 18) == 6 and gcd(17, 5) == 1 and gcd(10, 0) == 10
assert lcm(4, 6) == 12 and lcm(7, 3) == 21
""", "Euclid: gcd(a, b) = gcd(b, a mod b), and when b reaches 0, a is the answer. Then lcm = a·b / gcd. Use `//` to keep it an integer."),

S("Armstrong numbers", "medium", "A 3-digit Armstrong number equals the sum of the cubes of its digits (153 = 1³ + 5³ + 3³). Write `armstrong_numbers()` that returns all of them between 100 and 999.",
  """
def armstrong_numbers():
    result = []
    for n in range(100, 1000):
        total = sum(int(d) ** 3 for d in str(n))
        if total == n:
            result.append(n)
    return result

print(armstrong_numbers())   # [153, 370, 371, 407]
""", """
assert armstrong_numbers() == [153, 370, 371, 407]
""", "Turn the number into a string to visit each digit, cube it, and add. A comprehension inside `sum` keeps it short."),

S("Star pyramid", "medium", "Write `pyramid(n)` that **returns** the lines of a centred star pyramid as a list of strings. `pyramid(3)` → `['  *', ' ***', '*****']`.",
  """
def pyramid(n):
    lines = []
    for i in range(1, n + 1):
        lines.append(" " * (n - i) + "*" * (2 * i - 1))
    return lines

for line in pyramid(3):
    print(line)
""", """
assert pyramid(1) == ["*"]
assert pyramid(3) == ["  *", " ***", "*****"]
assert pyramid(5)[-1] == "*" * 9 and pyramid(5)[0] == "    *"
""", "Row i has `n - i` leading spaces and `2i - 1` stars. String repetition (`\" \" * k`) builds each row with no inner loop."),

S("Perfect numbers", "hard", "A perfect number equals the sum of its proper divisors (6 = 1 + 2 + 3). Write `perfect_numbers(limit)` returning all perfect numbers ≤ limit.",
  """
def perfect_numbers(limit):
    result = []
    for n in range(2, limit + 1):
        total = 1
        d = 2
        while d * d <= n:
            if n % d == 0:
                total += d
                if d != n // d:
                    total += n // d
            d += 1
        if total == n:
            result.append(n)
    return result

print(perfect_numbers(10000))   # [6, 28, 496, 8128]
""", """
assert perfect_numbers(30) == [6, 28]
assert perfect_numbers(10000) == [6, 28, 496, 8128]
""", "Divisors come in pairs (d, n/d), so loop only up to √n and add both, taking care not to add √n twice for square numbers. Start the total at 1, because 1 divides everything but n itself isn't counted."),
]
