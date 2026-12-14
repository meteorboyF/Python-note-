SLUG = "prep-errors-output"
TITLE = "Output: print & f-strings"
INTRO = """
Errors in this topic: `print` separators (`sep`, `end`), joining text and numbers with `+`, the **missing `f`** in f-strings, wrong braces, format specs (`:.2f`, `:>10`, `:.1%`), and `print` returning `None`.
"""

PROBLEMS = [
P("Greeting with an f-string", "basic",
  "Read a name and print `Hello, Ada!`.",
  """
name = input("Name: ")
print(f"Hello, {name}!")
""",
  [(2, 'print("Hello, {name}!")', "Without the **`f` prefix**, the braces are printed literally: `Hello, {name}!`.")],
  stdin="Ada"),

P("Price with two decimals", "basic",
  "Print the price 1234.5 as `Price: 1234.50`.",
  """
price = 1234.5
print(f"Price: {price:.2f}")
""",
  [(2, 'print(f"Price: {price:2f}")', "The format spec needs a **dot** for decimals: `:.2f`. `:2f` means *width* 2, giving `1234.500000`.")]),

P("Print on one line", "basic",
  "Print `1-2-3` and then `done` on the same line: `1-2-3 done`.",
  """
print(1, 2, 3, sep="-", end=" ")
print("done")
""",
  [(1, 'print(1, 2, 3, sep="-")', "Without `end=\" \"`, print ends with a newline, so `done` goes onto the next line.")]),

P("Percentage format", "medium",
  "Print 0.256 as a percentage with one decimal: `Score: 25.6%`.",
  """
score = 0.256
print(f"Score: {score:.1%}")
""",
  [(2, 'print(f"Score: {score:.1}%")', "`:.1` means one significant digit (`0.3`), and the `%` outside the braces is just text. The **percent format** is `:.1%` inside the braces (it multiplies by 100).")]),

P("Quotes inside an f-string", "medium",
  "Print `Nadia lives in Dhaka` from a dictionary.",
  """
user = {"name": "Nadia", "city": "Dhaka"}
print(f"{user['name']} lives in {user['city']}")
""",
  [(2, 'print(f"{user[name]} lives in {user[city]}")', "Inside the braces this is normal Python: `user[name]` looks for a **variable** called `name` (NameError). Dictionary keys need quotes, and inside a `\"...\"` f-string use the other quote type: `user['name']`.")]),

P("Aligned table row", "hard",
  "Print the name left-aligned in 10 characters and the marks right-aligned in 5: `Ada          91`.",
  """
name, mark = "Ada", 91
print(f"{name:<10}{mark:>5}")
""",
  [(2, 'print(f"{name:>10}{mark:<5}")', "The alignment signs are swapped: `<` is **left**-align and `>` is **right**-align.")]),

P("Debug print", "hard",
  "Print `x = 42` and `y = 7.50` using f-strings.",
  """
x = 42
y = 7.5
print(f"{x = }")
print(f"y = {y:.2f}")
""",
  [(3, 'print(f"x = {X}")', "`X` (capital) isn't defined: names are case-sensitive (**NameError**). The debug form `f\"{x = }\"` prints both the name and the value."),
   (4, 'print(f"y = {y:.2d}")', "`d` is the format code for **integers**: using it on a float raises **ValueError**. Use `f` for decimals.")]),

P("Join text and a number", "basic",
  "Print `Total: 50`.",
  """
total = 50
print("Total: " + str(total))
""",
  [(2, 'print("Total: " + total)', "You can't `+` a string and an int (**TypeError**). Use `str(total)`, a comma, or an f-string.")]),

P("Separator", "basic",
  "Print the date as `14/12/2026`.",
  """
d, m, y = 14, 12, 2026
print(d, m, y, sep="/")
""",
  [(2, 'print(d, m, y, sep=/)', "The separator must be a **string**: `sep=\"/\"` (SyntaxError).")]),

P("Missing f", "basic",
  "Print `Area = 12` using an f-string.",
  """
w, h = 3, 4
print(f"Area = {w * h}")
""",
  [(2, 'print("Area = {w * h}")', "Without the `f` prefix the braces are printed as they are: `Area = {w * h}`.")]),

P("Print returns None", "basic",
  "Store `double(4)` and print it: 8.",
  """
def double(x):
    return x * 2

result = double(4)
print(result)
""",
  [(2, "    print(x * 2)", "`print` only shows the value. The function then returns **None**, so `result` is None and the last line prints `None` (after an `8`). Use `return`.")]),

P("Several lines with one print", "medium",
  "Print `Ada`, `Bob`, `Cy` on separate lines with a single `print`.",
  """
names = ["Ada", "Bob", "Cy"]
print(*names, sep="\\n")
""",
  [(2, "print(names)", "This prints the **list** `['Ada', 'Bob', 'Cy']`. Unpack it with `*names` and separate with a newline.")]),

P("Round for display", "medium",
  "Print 12.3456 with two decimals: `12.35`.",
  """
x = 12.3456
print(f"{x:.2f}")
""",
  [(2, 'print(f"{x:.2}")', "`:.2` means 2 **significant digits**, so it prints `12`. A fixed number of decimal places needs the `f` type: `:.2f`.")]),

P("Right-aligned numbers", "medium",
  "Print 7 and 123 right-aligned in width 5: `    7` and `  123`.",
  """
for n in [7, 123]:
    print(f"{n:>5}")
""",
  [(2, '    print(f"{n:5<}")', "The fill and alignment are in the wrong order: the format is `[fill]align width`, so `:>5` (or `:5` for numbers). `5<` means *fill with 5s, left-aligned*, which is invalid here (ValueError).")]),

P("Thousands separator", "hard",
  "Print 1234567.891 as `1,234,567.89`.",
  """
amount = 1234567.891
print(f"{amount:,.2f}")
""",
  [(2, 'print(f"{amount:.2f,}")', "The comma must come **before** the precision: `:,.2f` (ValueError: invalid format specifier).")]),
]
