SLUG = "prep-errors-conditions"
TITLE = "if / elif / else"
INTRO = """
Errors in this topic: the **missing colon**, **indentation**, `else if` instead of `elif`, `=` in a condition, the **order of `elif` branches**, overlapping ranges, and `else` with a condition.
"""

PROBLEMS = [
P("Positive or negative", "basic",
  "Print whether -4 is positive, negative or zero.",
  """
n = -4
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
""",
  [(2, "if n > 0", "Every `if` / `elif` / `else` line must end with a **colon** (SyntaxError)."),
   (4, "else if n < 0:", "Python's keyword is **`elif`**, not `else if` (SyntaxError).")]),

P("Pass or fail", "basic",
  "Print `pass` for a mark of 55 (pass mark 40).",
  """
mark = 55
if mark >= 40:
    print("pass")
else:
    print("fail")
""",
  [(3, 'print("pass")', "The body of an `if` must be **indented** (IndentationError: expected an indented block)."),
   (4, "else", "`else` also needs a colon.")]),

P("Grade ladder", "basic",
  "Print the grade for 65: A (≥ 80), B (≥ 70), C (≥ 60), else F.",
  """
mark = 65
if mark >= 80:
    grade = "A"
elif mark >= 70:
    grade = "B"
elif mark >= 60:
    grade = "C"
else:
    grade = "F"
print(grade)
""",
  [(2, "if mark >= 60:", "**Order matters**: the first true branch wins. With the cutoffs from low to high (and the letters attached to the wrong cutoffs), 65 passes the first test and gets an A. Check the highest cutoff first."),
   (6, "elif mark >= 80:", "The cutoffs must go from high to low.")]),

P("Equality check", "basic",
  "Print `match` when the password is `abc123`.",
  """
password = "abc123"
if password == "abc123":
    print("match")
""",
  [(2, 'if password = "abc123":', "`=` assigns. Comparison is `==` (SyntaxError)."),]),

P("Else with a condition", "basic",
  "Print `big` if x > 10, otherwise `small`. Here x = 3.",
  """
x = 3
if x > 10:
    print("big")
else:
    print("small")
""",
  [(4, "else x <= 10:", "`else` takes **no condition**: it catches everything else (SyntaxError). Use `elif` if you need a condition.")]),

P("Largest of three", "medium",
  "Print the largest of 4, 9, 2.",
  """
a, b, c = 4, 9, 2
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print(largest)
""",
  [(2, "if a >= b or a >= c:", "With `or`, `a` only needs to beat **one** of the others (4 ≥ 2 is True) and wins wrongly. It must beat both: `and`."),
   (8, "print(Largest)", "`Largest` isn't defined (NameError): the variable is `largest`.")]),

P("Inconsistent indentation", "medium",
  "Print `adult` and `can vote` for age 20.",
  """
age = 20
if age >= 18:
    print("adult")
    print("can vote")
""",
  [(4, "      print(\"can vote\")", "All lines in a block must use the **same indentation** (IndentationError: unexpected indent).")]),

P("Range check", "medium",
  "Print `teen` for ages 13 to 19 (inclusive). Here age is 19.",
  """
age = 19
if 13 <= age <= 19:
    print("teen")
else:
    print("not teen")
""",
  [(2, "if 13 < age < 19:", "Strict `<` **excludes** 13 and 19, but the task says inclusive. Use `<=` on both sides.")]),

P("Nested if", "medium",
  "Print `free entry` only for students under 12. Here is_student = True, age = 10.",
  """
is_student = True
age = 10
if is_student:
    if age < 12:
        print("free entry")
    else:
        print("half price")
else:
    print("full price")
""",
  [(4, "if age < 12:", "The inner `if` must be **indented further** than the outer one (IndentationError: expected an indented block)."),
   (5, '        print("free entry"', "Missing closing bracket (SyntaxError).")]),

P("String comparison", "medium",
  "Print `welcome back` when the user types `Admin` (any capitalisation).",
  """
user = input().strip()
if user.lower() == "admin":
    print("welcome back")
else:
    print("who are you?")
""",
  [(2, 'if user == "admin":', "`\"Admin\" == \"admin\"` is False: string comparison is **case-sensitive**. Compare `user.lower()`.")],
  stdin="Admin"),

P("Multiple independent ifs", "hard",
  "Classify 15: print only `fizzbuzz` (divisible by 3 and 5), not also `fizz` and `buzz`.",
  """
n = 15
if n % 15 == 0:
    print("fizzbuzz")
elif n % 3 == 0:
    print("fizz")
elif n % 5 == 0:
    print("buzz")
""",
  [(4, "if n % 3 == 0:", "Separate `if`s are **all** checked, so 15 also prints `fizz`. Use `elif` so only one branch runs."),
   (6, "if n % 5 == 0:", "Same: use `elif`.")]),

P("Empty input check", "hard",
  "Print `empty` when the list has no items.",
  """
items = []
if not items:
    print("empty")
else:
    print(len(items), "items")
""",
  [(2, "if items == None:", "An empty list is **not** `None`, so this is False. An empty list is *falsy*: test `if not items:` (or `len(items) == 0`).")]),

P("Ticket price", "hard",
  "Ticket: under 5 free, 5–17 costs 50, 18+ costs 100. Print the price for age 18.",
  """
age = 18
if age < 5:
    price = 0
elif age < 18:
    price = 50
else:
    price = 100
print(price)
""",
  [(4, "elif age <= 18:", "`<= 18` puts 18-year-olds in the child price (50). 18 is an adult: the boundary is `< 18`."),
   (8, "print(Price)", "`Price` isn't defined (NameError).")]),

P("Ternary expression", "hard",
  "Set `status` to `even`/`odd` in one line for n = 8 and print it.",
  """
n = 8
status = "even" if n % 2 == 0 else "odd"
print(status)
""",
  [(2, 'status = if n % 2 == 0 "even" else "odd"', "The conditional expression is **`A if condition else B`** (SyntaxError otherwise).")]),

P("Login attempts", "hard",
  "Print `locked` after 3 or more failed attempts. Here failed = 3.",
  """
failed = 3
if failed >= 3:
    print("locked")
elif failed > 0:
    print("try again")
else:
    print("welcome")
""",
  [(2, "if failed > 3:", "`> 3` misses exactly 3 attempts (prints `try again`). The task says 3 **or more**: `>= 3`."),
   (7, 'print("welcome")', "The body of `else` must be **indented** (IndentationError: expected an indented block after 'else').")]),
]
