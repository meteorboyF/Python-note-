SLUG = "prep-errors-input"
TITLE = "Input (reading what the user types)"
INTRO = """
Errors in this topic: **`input()` always returns a string**, converting at the wrong time (or never), `int()` on decimal text, reading several values from one line (`split`, `map`), stripping spaces, and sentinel loops that never read the next line.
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

P("Age in 5 years", "basic",
  "Read an age and print `In 5 years you will be 26`.",
  """
age = int(input("Age: "))
print("In 5 years you will be", age + 5)
""",
  [(1, 'age = input("Age: ")', "`age` is text, so `age + 5` raises **TypeError**. Convert with `int()`."),
   (2, 'print("In 5 years you will be" age + 5)', "A **comma** is needed between the two print arguments (SyntaxError).")],
  stdin="21"),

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

P("Name and age", "basic",
  "Read a name and an age, then print `Ada is 36 years old`.",
  """
name = input("Name: ")
age = int(input("Age: "))
print(name, "is", age, "years old")
""",
  [(1, 'name = input("Name: "', "The closing bracket is missing (SyntaxError)."),
   (3, 'print(name + " is " + age + " years old")', "`age` is an int, and `+` can't join a str and an int (**TypeError**). Use commas in `print` (or an f-string, or `str(age)`).")],
  stdin="Ada\n36"),

P("Average of three inputs", "basic",
  "Read three marks (one per line) and print their average, `80.0`.",
  """
a = float(input())
b = float(input())
c = float(input())
print((a + b + c) / 3)
""",
  [(2, "b = input()", "`b` stays a string, so `a + b` raises TypeError. Convert every input."),
   (4, "print(a + b + c / 3)", "Precedence: only `c` is divided by 3. Put the sum in brackets.")],
  stdin="70\n90\n80"),

P("Read a list of names", "basic",
  "The user types `Ada, Bob, Cy`. Print the names as a list without spaces: `['Ada', 'Bob', 'Cy']`.",
  """
names = [n.strip() for n in input().split(",")]
print(names)
""",
  [(1, "names = input().split()", "`split()` with no argument splits on **spaces**, so the commas stay attached: `['Ada,', 'Bob,', 'Cy']`. Split on `\",\"` and strip each piece.")],
  stdin="Ada, Bob, Cy"),

P("Convert once", "medium",
  "Read a number n and print n squared and n doubled: `49 14`.",
  """
n = int(input())
print(n * n, n * 2)
""",
  [(1, "n = input()", "`\"7\" * \"7\"` raises TypeError (you can't multiply two strings), and `\"7\" * 2` would print `77`. Convert once, right when you read it.")],
  stdin="7"),

P("Input inside a loop", "medium",
  "Read 3 numbers (one per line) and print their total, 60.",
  """
total = 0
for i in range(3):
    x = int(input())
    total += x
print(total)
""",
  [(3, "x = int(input())", "Inside the `for` body, the line must be **indented** (IndentationError)."),
   (4, "    total = x", "`total = x` replaces the total each time, so only the last number survives. Use `+=`.")],
  stdin="10\n20\n30"),

P("Width and height on one line", "medium",
  "The user types `4 2.5`. Print the area, `10.0`.",
  """
w, h = map(float, input().split())
print(w * h)
""",
  [(1, "w, h = map(int, input().split())", "`int(\"2.5\")` raises ValueError. Decimal input needs `float`.")],
  stdin="4 2.5"),

P("Menu choice", "hard",
  "Read a menu choice and print `You picked tea` for 1, `You picked coffee` for 2.",
  """
choice = int(input("1) tea  2) coffee: "))
if choice == 1:
    print("You picked tea")
elif choice == 2:
    print("You picked coffee")
else:
    print("Unknown choice")
""",
  [(1, 'choice = input("1) tea  2) coffee: ")', "`input` gives the string `\"2\"`, and `\"2\" == 2` is **False**, so every choice falls into `else`. Convert with `int()` (or compare with `\"2\"`)."),],
  stdin="2"),
]
