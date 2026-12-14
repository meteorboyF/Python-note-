SLUG = "prep-errors-variables"
TITLE = "Variables & data types"
INTRO = """
Errors in this topic: **naming rules** (no digits first, no spaces, no keywords), **case-sensitive names**, **undefined names**, **mixing `str` and `int`**, **wrong conversions** (`int("3.5")`), quotes, and integer vs float division.
"""

PROBLEMS = [
P("Student record", "basic",
  "Store a student's name, age and CGPA, then print them on one line.",
  """
name = "Rahim"
age = 21
cgpa = 3.75
print(name, age, cgpa)
""",
  [(1, 'name = "Rahim', "The string has no closing quote: **SyntaxError: unterminated string literal**."),
   (4, "print(Name, age, cgpa)", "Python is **case-sensitive**: `Name` was never defined (**NameError**). The variable is `name`.")]),

P("Rectangle area", "basic",
  "Compute and print the area of a 7 × 4 rectangle.",
  """
length = 7
width = 4
area = length * width
print("Area:", area)
""",
  [(2, "2width = 4", "A variable name **cannot start with a digit**: SyntaxError."),
   (3, "area = length x width", "`x` isn't an operator. Multiplication is `*`."),
   (4, 'print("Area:" area)', "Arguments to `print` must be separated by a **comma**.")]),

P("Age next year", "basic",
  "Print `Next year you will be 22` for age 21.",
  """
age = 21
next_age = age + 1
print("Next year you will be " + str(next_age))
""",
  [(1, 'age = "21"', "`\"21\"` is a **string**, so `age + 1` raises TypeError. Store the number `21`."),
   (3, 'print("Next year you will be " + next_age)', "You can't `+` a string and an int (**TypeError**). Convert with `str(next_age)` (or use an f-string).")]),

P("Swap two values", "basic",
  "Swap `a` and `b`, then print `a = 9 b = 4`.",
  """
a = 4
b = 9
a, b = b, a
print("a =", a, "b =", b)
""",
  [(3, "a = b\nb = a", "Assigning one after the other **loses** the old value of `a`: both end up 9. Swap in one step with tuple unpacking."),]),

P("Average of three marks", "basic",
  "Print the average of 80, 90 and 70, which is 80.0.",
  """
m1 = 80
m2 = 90
m3 = 70
avg = (m1 + m2 + m3) / 3
print(avg)
""",
  [(4, "avg = m1 + m2 + m3 / 3", "**Precedence**: `/` happens before `+`, so this computes `80 + 90 + 23.3`. Add brackets around the sum."),
   (5, "print(Avg)", "`Avg` ≠ `avg`: names are case-sensitive (**NameError**).")]),

P("Keyword as a name", "basic",
  "Store a class name and a count, then print them.",
  """
class_name = "CSE110"
count = 45
print(class_name, count)
""",
  [(1, 'class = "CSE110"', "`class` is a **reserved keyword**: you can't use it as a variable name (SyntaxError). Use `class_name`."),
   (3, "print(class, count)", "Same keyword problem when using it.")]),

P("Total price", "basic",
  "A pen costs 12.5 taka. Print the price of 4 pens: `Total: 50.0`.",
  """
price = 12.5
qty = 4
total = price * qty
print("Total:", total)
""",
  [(1, 'price = "12.5"', "A price in quotes is text. `\"12.5\" * 4` would *repeat* the string: `12.512.512.512.5`."),
   (3, "total = price * Qty", "`Qty` isn't defined: the variable is `qty` (**NameError**).")]),

P("Convert input-like text", "medium",
  "Convert the texts `\"7\"` and `\"2.5\"` to numbers and print their sum, 9.5.",
  """
a_text = "7"
b_text = "2.5"
a = int(a_text)
b = float(b_text)
print(a + b)
""",
  [(4, "b = int(b_text)", "`int(\"2.5\")` raises **ValueError**: `int()` only accepts whole-number text. Use `float()`."),
   (5, "print(a_text + b)", "`a_text` is still the string `\"7\"`. Use the converted number `a`.")]),

P("Integer division", "medium",
  "Split 17 chocolates among 5 friends: print how many each gets (3) and how many are left (2).",
  """
chocolates = 17
friends = 5
each = chocolates // friends
left = chocolates % friends
print(each, left)
""",
  [(3, "each = chocolates / friends", "`/` is true division and gives `3.4`. Whole chocolates need **floor division** `//`."),
   (4, "left = chocolates // friends", "The leftover is the **remainder**: use `%`, not `//`.")]),

P("Multiple assignment", "medium",
  "Give `x`, `y`, `z` the values 1, 2, 3 in one line and print their sum, 6.",
  """
x, y, z = 1, 2, 3
print(x + y + z)
""",
  [(1, "x, y, z = 1, 2", "**ValueError: not enough values to unpack**: three names need exactly three values."),]),

P("Type check", "medium",
  "Print the types of 5, 5.0 and \"5\": `<class 'int'> <class 'float'> <class 'str'>`.",
  """
a = 5
b = 5.0
c = "5"
print(type(a), type(b), type(c))
""",
  [(3, "c = '5\"", "The quotes don't match: a string opened with `'` must close with `'` (SyntaxError)."),
   (4, "print(type(a), type(b), type(c)", "Missing closing bracket for `print(` (SyntaxError: '(' was never closed).")]),

P("Circle area", "medium",
  "Print the area of a circle of radius 3 rounded to 2 decimals: `28.27`.",
  """
import math
r = 3
area = math.pi * r ** 2
print(round(area, 2))
""",
  [(1, "", "`math` was never imported, so `math.pi` raises **NameError**. Add `import math`."),
   (3, "area = math.pi * r ^ 2", "`^` is **bitwise XOR**, not power. Power is `**`. (Here `^` with a float even raises TypeError.)")]),

P("Constants and updates", "hard",
  "Start with a balance of 1000, add 10% interest, then print `Balance: 1100.0`.",
  """
balance = 1000
RATE = 0.10
balance = balance + balance * RATE
print("Balance:", balance)
""",
  [(2, "RATE = 10%", "`10%` isn't valid Python (SyntaxError). 10 percent is the number `0.10`."),
   (3, "balance + balance * RATE", "This line computes a value but **never stores it**: `balance` stays 1000. Assign it back: `balance = ...`.")]),

P("Name with spaces", "hard",
  "Store a first and last name and print the full name `Ada Lovelace`.",
  """
first_name = "Ada"
last_name = "Lovelace"
full_name = first_name + " " + last_name
print(full_name)
""",
  [(1, 'first name = "Ada"', "Variable names **can't contain spaces** (SyntaxError). Use an underscore: `first_name`."),
   (3, "full_name = first_name + last_name", "No space is added between the names: it prints `AdaLovelace`. Join with `\" \"` in between.")]),

P("Seconds to minutes", "hard",
  "Convert 135 seconds to minutes and seconds and print `2 min 15 sec`.",
  """
total = 135
minutes = total // 60
seconds = total % 60
print(minutes, "min", seconds, "sec")
""",
  [(2, "minutes = total / 60", "`/` gives `2.25`. Use `//` for whole minutes."),
   (3, "seconds = total - 60", "The remaining seconds are the **remainder** `total % 60` (15), not `total - 60` (75)."),
   (4, 'print(minutes, "min", second, "sec")', "`second` isn't defined: the variable is `seconds` (**NameError**).")]),
]
