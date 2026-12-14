SLUG = "prep-errors-io"
TITLE = "Input, output & f-strings"
INTRO = """
Errors in this topic: forgetting that **`input()` always returns a string**, converting at the wrong time, the missing `f` in f-strings, wrong braces, `print` separators, `sep`/`end`, and format specs like `:.2f`.
"""

PROBLEMS = [
P("Add two numbers", "basic",
  "Read two whole numbers and print their sum.",
  """
a = int(input("First: "))
b = int(input("Second: "))
print("Sum:", a + b)
""",
  [(1, 'a = input("First: ")', "`input()` returns a **string**: `\"3\" + \"4\"` is `\"34\"`, not 7. Convert with `int()`."),
   (2, 'b = input("Second: ")', "Same: convert the second input too.")],
  stdin="3\n4"),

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

P("Age in 5 years", "basic",
  "Read an age and print `In 5 years you will be 26`.",
  """
age = int(input("Age: "))
print("In 5 years you will be", age + 5)
""",
  [(1, 'age = input("Age: ")', "`age` is text, so `age + 5` raises **TypeError**. Convert with `int()`."),
   (2, 'print("In 5 years you will be" age + 5)', "A **comma** is needed between the two print arguments (SyntaxError).")],
  stdin="21"),

P("Print on one line", "basic",
  "Print `1-2-3` and then `done` on the same line: `1-2-3 done`.",
  """
print(1, 2, 3, sep="-", end=" ")
print("done")
""",
  [(1, 'print(1, 2, 3, sep="-")', "Without `end=\" \"`, print ends with a newline, so `done` goes onto the next line.")]),

P("Rectangle from input", "medium",
  "Read the length and width as decimals and print `Area = 7.5`.",
  """
length = float(input())
width = float(input())
area = length * width
print(f"Area = {area}")
""",
  [(1, "length = int(input())", "`int(\"2.5\")` raises **ValueError**. Use `float()` for decimal input."),
   (4, 'print(f"Area = (area)")', "f-string placeholders use **curly braces** `{}`, not round brackets.")],
  stdin="2.5\n3"),

P("Two numbers on one line", "medium",
  "The user types `10 20` on one line. Print their product, 200.",
  """
a, b = input().split()
a, b = int(a), int(b)
print(a * b)
""",
  [(1, "a, b = input()", "`input()` returns one string. Unpacking `\"10 20\"` into two names fails (**ValueError: too many values to unpack**). Split it first."),
   (3, "print(a * b", "The closing bracket is missing (SyntaxError).")],
  stdin="10 20"),

P("Sum of a line of numbers", "medium",
  "The user types `4 8 15`. Print the total, 27.",
  """
nums = list(map(int, input().split()))
print(sum(nums))
""",
  [(1, "nums = input().split()", "This gives a list of **strings** `['4', '8', '15']`, and `sum` can't add strings (TypeError). Convert each with `map(int, ...)`.")],
  stdin="4 8 15"),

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

P("Yes / no answer", "medium",
  "The user types ` YES `. Print `continuing` if the answer is yes (any case, any spaces).",
  """
answer = input().strip().lower()
if answer == "yes":
    print("continuing")
else:
    print("stopping")
""",
  [(1, "answer = input()", "`\" YES \"` doesn't equal `\"yes\"`. Normalise first with `.strip().lower()`.")],
  stdin=" YES "),

P("Aligned table row", "hard",
  "Print the name left-aligned in 10 characters and the marks right-aligned in 5: `Ada          91`.",
  """
name, mark = "Ada", 91
print(f"{name:<10}{mark:>5}")
""",
  [(2, 'print(f"{name:>10}{mark:<5}")', "The alignment signs are swapped: `<` is **left**-align and `>` is **right**-align.")]),

P("Bill with tip", "hard",
  "Read the bill (1850) and the tip percent (10). Print `Total: 2,035.00`.",
  """
bill = float(input("Bill: "))
tip = float(input("Tip %: "))
total = bill + bill * tip / 100
print(f"Total: {total:,.2f}")
""",
  [(3, "total = bill + bill * tip", "The tip is a **percentage**: divide by 100, or the total becomes 20,350."),
   (4, 'print("Total: {total:,.2f}")', "The **`f` prefix** is missing, so the placeholder is printed literally.")],
  stdin="1850\n10"),

P("Read until done", "hard",
  "Read scores until the user types `done`, then print the count and the total: `3 49`.",
  """
total = 0
count = 0
line = input()
while line != "done":
    total += int(line)
    count += 1
    line = input()
print(count, total)
""",
  [(5, "    total += line", "`line` is a **string**: `0 += \"12\"` raises TypeError. Convert with `int(line)`."),
   (7, "", "Without reading the next line, `line` never changes: an **infinite loop**.")],
  stdin="12\n7\n30\ndone"),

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
]
