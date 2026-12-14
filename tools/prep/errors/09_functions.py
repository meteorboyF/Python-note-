SLUG = "prep-errors-functions"
TITLE = "Functions"
INTRO = """
Errors in this topic: **`print` instead of `return`**, missing `return` (gives `None`), calling before defining, wrong number of arguments, **local vs global** scope (`UnboundLocalError`), the **mutable default argument**, recursion without a base case, and default parameters before non-default ones.
"""

PROBLEMS = [
P("Square function", "basic",
  "Define `square(n)` and print `square(4) + 1` = 17.",
  """
def square(n):
    return n * n

print(square(4) + 1)
""",
  [(1, "def square(n)", "A `def` line needs a **colon** (SyntaxError)."),
   (2, "    print(n * n)", "`print` only **shows** the value and the function returns `None`, so `None + 1` raises TypeError. Use `return`.")]),

P("Call before define", "basic",
  "Print `Hello, Ada`.",
  """
def greet(name):
    return "Hello, " + name

print(greet("Ada"))
""",
  [((1, 4), 'print(greet("Ada"))\ndef greet(name):\n    return "Hello, " + name', "Python runs top to bottom: the function must be **defined before it's called** (NameError: name 'greet' is not defined). Move the call below the `def`.")]),

P("Missing argument", "basic",
  "Print the area of a 3 × 5 rectangle: 15.",
  """
def area(w, h):
    return w * h

print(area(3, 5))
""",
  [(4, "print(area(3))", "`area` needs **two** arguments (TypeError: missing 1 required positional argument: 'h').")]),

P("Return early", "basic",
  "`is_even(7)` should print `False`.",
  """
def is_even(n):
    if n % 2 == 0:
        return True
    return False

print(is_even(7))
""",
  [(4, "", "With no `return` at the end, an odd number falls off the end of the function and it returns **`None`**, not `False`.")]),

P("Default arguments", "basic",
  "`power(3)` should give 9 (exponent 2 by default), and `power(2, 3)` 8.",
  """
def power(base, exp=2):
    return base ** exp

print(power(3), power(2, 3))
""",
  [(1, "def power(exp=2, base):", "A parameter **with** a default can't come before one **without** a default (SyntaxError)."),]),

P("Global counter", "medium",
  "Each call to `tick()` increases the global counter. Print 2.",
  """
count = 0

def tick():
    global count
    count += 1

tick()
tick()
print(count)
""",
  [(4, "", "Assigning to `count` inside the function makes it **local**, so `count += 1` reads it before it's set: **UnboundLocalError**. Declare `global count` (better: return the new value).")]),

P("Return several values", "medium",
  "Return the min and the max of `[4, 9, 1]` and print `1 9`.",
  """
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([4, 9, 1])
print(lo, hi)
""",
  [(2, "    return min(nums)\n    return max(nums)", "A function stops at the **first `return`**: the second line never runs, so only one value comes back and unpacking into two names fails. Return a tuple."),]),

P("Local variable outside", "medium",
  "Compute a total inside a function and print it: 6.",
  """
def add_all(nums):
    total = 0
    for n in nums:
        total += n
    return total

result = add_all([1, 2, 3])
print(result)
""",
  [(5, "", "Without `return`, the function returns `None`."),
   (8, "print(total)", "`total` is **local** to the function and doesn't exist outside (NameError). Use the returned value.")]),

P("Mutable default argument", "medium",
  "Each call should start a fresh list: print `['a'] ['b']`.",
  """
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("a"), add_item("b"))
""",
  [(1, "def add_item(item, items=[]):", "The default list is created **once** and shared by every call, so the second call returns `['a', 'b']`. Use `None` and create the list inside."),
   ((2, 3), "", "Create a **new** list inside the function when none is passed.")]),

P("Recursive factorial", "medium",
  "Print `factorial(5)` = 120.",
  """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
""",
  [((2, 3), "", "Without a **base case**, the recursion never stops: RecursionError (maximum recursion depth exceeded).")]),

P("Keyword arguments", "medium",
  "Call `describe` with keywords and print `Ada is 36`.",
  """
def describe(name, age):
    return f"{name} is {age}"

print(describe(age=36, name="Ada"))
""",
  [(4, 'print(describe(age=36, "Ada"))', "A **positional argument can't follow a keyword argument** (SyntaxError). Name both, or put the positional one first.")]),

P("Lambda", "hard",
  "Sort the words by length: `['go', 'java', 'python']`.",
  """
words = ["python", "go", "java"]
print(sorted(words, key=lambda w: len(w)))
""",
  [(2, "print(sorted(words, key=lambda w: return len(w)))", "A lambda is a **single expression**: no `return` keyword (SyntaxError).")]),

P("Recursion that doesn't shrink", "hard",
  "Sum 1 to n recursively: `sum_to(4)` = 10.",
  """
def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)

print(sum_to(4))
""",
  [(4, "    return n + sum_to(n)", "The recursive call must work on a **smaller** problem (`n - 1`). `sum_to(n)` calls itself forever (RecursionError).")]),

P("Function as a value", "hard",
  "Apply `double` to each number: `[2, 4, 6]`.",
  """
def double(x):
    return x * 2

print(list(map(double, [1, 2, 3])))
""",
  [(4, "print(list(map(double(), [1, 2, 3])))", "`double()` **calls** the function with no argument (TypeError). Pass the function itself: `map(double, ...)`.")]),

P("Validate inside a function", "hard",
  "`safe_div(10, 0)` should return `None`, `safe_div(10, 4)` 2.5. Print both.",
  """
def safe_div(a, b):
    if b == 0:
        return None
    return a / b

print(safe_div(10, 0), safe_div(10, 4))
""",
  [(2, "    if b = 0:", "`=` in a condition (SyntaxError): use `==`."),
   (4, "    return a // b", "`//` floors: `10 // 4` is 2, not 2.5. Use `/`.")]),
]
