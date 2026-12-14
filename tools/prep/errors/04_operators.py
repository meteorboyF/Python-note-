SLUG = "prep-errors-operators"
TITLE = "Operators & expressions"
INTRO = """
Errors in this topic: `=` vs `==`, `/` vs `//` vs `%`, `**` vs `^`, **precedence** (brackets), `and`/`or` misuse, comparison chains, `is` vs `==`, and augmented assignment.
"""

PROBLEMS = [
P("Even or odd", "basic",
  "Print whether 7 is even or odd.",
  """
n = 7
if n % 2 == 0:
    print("even")
else:
    print("odd")
""",
  [(2, "if n % 2 = 0:", "`=` is **assignment**. Comparing needs `==` (SyntaxError)."),]),

P("Power", "basic",
  "Print 2 to the power 10, which is 1024.",
  """
base = 2
exp = 10
print(base ** exp)
""",
  [(3, "print(base ^ exp)", "`^` is **bitwise XOR** (2 ^ 10 = 8). Power is `**`.")]),

P("Average", "basic",
  "Print the average of 4 and 7, which is 5.5.",
  """
a = 4
b = 7
print((a + b) / 2)
""",
  [(3, "print(a + b / 2)", "**Precedence**: `/` runs before `+`, so this is `4 + 3.5`. Put the sum in brackets."),]),

P("Last digit", "basic",
  "Print the last digit of 1234, which is 4.",
  """
n = 1234
print(n % 10)
""",
  [(2, "print(n / 10)", "`n / 10` is `123.4`. The **remainder** after dividing by 10 is the last digit: `%`.")]),

P("Increment a counter", "basic",
  "Increase `count` by 1 three times and print 3.",
  """
count = 0
count += 1
count += 1
count += 1
print(count)
""",
  [(2, "count =+ 1", "`=+ 1` means `count = +1`, which just sets it to 1 every time. The operator is `+=`."),
   (3, "count =+ 1", "Same mistake."),
   (4, "count++", "Python has **no `++` operator** (SyntaxError). Use `count += 1`.")]),

P("In range", "basic",
  "Print `True` because 15 is between 10 and 20.",
  """
x = 15
print(10 < x < 20)
""",
  [(2, "print(10 < x > 20)", "`10 < x > 20` means `10 < x and x > 20`, which is False. A range check is `10 < x < 20`.")]),

P("Leap year", "medium",
  "Print `True` for 2024: divisible by 4 and not by 100, or divisible by 400.",
  """
year = 2024
leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(leap)
""",
  [(2, "leap = (year % 4 == 0 and year % 100 != 0) or year % 400 = 0", "The last comparison uses `=` instead of `==` (SyntaxError)."),]),

P("Discount", "medium",
  "Apply a 20% discount to 500 and print `400.0`.",
  """
price = 500
discount = 20
final = price - price * discount / 100
print(final)
""",
  [(3, "final = price - price * discount // 100", "`500 * 20 // 100` works here, but `//` **floors** and gives an int (400). The task wants true division and a float (`400.0`). Use `/`."),]),

P("Absolute difference", "medium",
  "Print the distance between 3 and 10, which is 7.",
  """
a = 3
b = 10
print(abs(a - b))
""",
  [(3, "print(a - b)", "`3 - 10` is `-7`. A distance is never negative: use `abs()`.")]),

P("Multiple conditions", "medium",
  "Print `ok` if `x` is 5 or 7, otherwise `not ok`. Here x is 6.",
  """
x = 6
if x == 5 or x == 7:
    print("ok")
else:
    print("not ok")
""",
  [(2, "if x == 5 or 7:", "`x == 5 or 7` reads as `(x == 5) or 7`, and `7` is **always truthy**, so it's always True. Repeat the comparison: `x == 5 or x == 7` (or `x in (5, 7)`).")]),

P("Compare with None", "medium",
  "Print `missing` when `value` is None.",
  """
value = None
if value is None:
    print("missing")
""",
  [(2, "if value = None:", "`=` is assignment (SyntaxError). The correct check for None is `is None`."),]),

P("Celsius to Fahrenheit", "medium",
  "Convert 100 °C to Fahrenheit and print `212.0`.",
  """
c = 100
f = c * 9 / 5 + 32
print(f)
""",
  [(2, "f = c * 9 // 5 + 32", "Floor division is the wrong operator for a formula: it truncates. Use `/` (this also prints an int, 212)."),]),

P("Digit sum of a 3-digit number", "hard",
  "Print the sum of the digits of 472, which is 13.",
  """
n = 472
d1 = n // 100
d2 = n // 10 % 10
d3 = n % 10
print(d1 + d2 + d3)
""",
  [(2, "d1 = n / 100", "`472 / 100` is `4.72`. The hundreds digit needs **floor division** `//`."),
   (3, "d2 = n % 10 // 10", "Wrong order: `472 % 10` is `2` and `2 // 10` is `0`. The tens digit is `n // 10 % 10`.")]),

P("Not operator", "hard",
  "Print `allowed` when the user is NOT banned.",
  """
banned = False
if not banned:
    print("allowed")
""",
  [(2, "if !banned:", "Python uses the **word** `not`, not `!` (SyntaxError)."),]),

P("Compound interest", "hard",
  "Print 1000 × (1 + 0.05)³ rounded to 2 decimals: `1157.63`.",
  """
p = 1000
r = 0.05
n = 3
amount = p * (1 + r) ** n
print(round(amount, 2))
""",
  [(4, "amount = p * 1 + r ** n", "Missing brackets: this computes `1000 * 1 + 0.05 ** 3`. The growth factor is `(1 + r) ** n`."),
   (5, "print(round(amount 2))", "Missing comma between `round`'s arguments (SyntaxError).")]),
]
