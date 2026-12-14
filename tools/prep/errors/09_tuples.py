SLUG = "prep-errors-tuples"
TITLE = "Tuples"
INTRO = """
Errors in this topic: tuples are **immutable** (no item assignment, no `append`), the one-element tuple `(5,)`, **unpacking** with the wrong number of names, tuples of tuples, sorting tuples with `key=`, and converting between tuples and lists.
"""

PROBLEMS = [
P("Tuple is immutable", "basic",
  "Change the point (3, 4) to (5, 4) and print it.",
  """
point = (3, 4)
point = (5, point[1])
print(point)
""",
  [(2, "point[0] = 5", "Tuples are **immutable**: item assignment raises **TypeError**. Build a new tuple.")]),

P("One-element tuple", "medium",
  "Make a tuple containing just 5 and print its length, 1.",
  """
t = (5,)
print(len(t))
""",
  [(1, "t = (5)", "`(5)` is just the **number 5** in brackets. `len(5)` raises TypeError. A one-element tuple needs a **trailing comma**: `(5,)`.")]),

P("Unpacking a tuple", "medium",
  "Unpack `(\"Ada\", 36, \"London\")` and print `Ada 36`.",
  """
person = ("Ada", 36, "London")
name, age, city = person
print(name, age)
""",
  [(2, "name, age = person", "Three values can't unpack into two names (**ValueError: too many values to unpack**).")]),

P("No append on tuples", "basic",
  "Add 4 to the end of `(1, 2, 3)` and print `(1, 2, 3, 4)`.",
  """
t = (1, 2, 3)
t = t + (4,)
print(t)
""",
  [(2, "t.append(4)", "Tuples are immutable and have **no `append`** (AttributeError). Build a new tuple with `+ (4,)`.")]),

P("Return two values", "basic",
  "A function returns the min and max. Print `1 9`.",
  """
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([4, 9, 1])
print(lo, hi)
""",
  [(5, "print(lo hi)", "Missing comma between the print arguments (SyntaxError)."),
   (4, "lo, hi = min_max[4, 9, 1]", "A function is **called** with round brackets: `min_max([4, 9, 1])`. Square brackets try to index the function (TypeError).")]),

P("Count in a tuple", "basic",
  "Print how many times 7 appears in `(7, 2, 7, 7)`: 3.",
  """
t = (7, 2, 7, 7)
print(t.count(7))
""",
  [(2, "print(t.count())", "`count` needs the value to count as an argument (TypeError: count() takes exactly one argument).")]),

P("Tuple to list and back", "basic",
  "Change the second item of `(\"a\", \"b\", \"c\")` to `\"x\"`, and print the tuple `('a', 'x', 'c')`.",
  """
t = ("a", "b", "c")
temp = list(t)
temp[1] = "x"
t = tuple(temp)
print(t)
""",
  [(3, 'temp[2] = "x"', "Indexes start at 0, so the **second** item is index 1."),
   (4, "t = temp", "`t` would now be a **list** `['a', 'x', 'c']`. Convert back with `tuple(temp)`.")]),

P("Swap with a tuple", "medium",
  "Swap `a` and `b` and print `a = 2 b = 1`.",
  """
a, b = 1, 2
a, b = b, a
print("a =", a, "b =", b)
""",
  [(2, "a = b, a", "This makes `a` the **tuple** `(2, 1)` and leaves `b` unchanged. Both names go on the left: `a, b = b, a`.")]),

P("Loop over pairs", "medium",
  "Print each student and mark: `Ada 90`, `Bob 75`.",
  """
records = [("Ada", 90), ("Bob", 75)]
for name, mark in records:
    print(name, mark)
""",
  [(2, "for name, mark in records", "Missing colon (SyntaxError)."),
   (3, "    print(records[0], records[1])", "This prints the **same two tuples** every time. Use the unpacked loop variables.")]),

P("Sort tuples by the second item", "medium",
  "Sort `(product, price)` pairs by price, cheapest first: `[('pen', 10), ('ink', 25), ('bag', 50)]`.",
  """
items = [("bag", 50), ("pen", 10), ("ink", 25)]
items.sort(key=lambda t: t[1])
print(items)
""",
  [(2, "items.sort(key=lambda t: t[2])", "Each tuple has indexes 0 and 1. `t[2]` raises **IndexError**: the price is `t[1]`.")]),

P("Tuple in a dictionary key", "medium",
  "Store the distance between cities as `dist[(\"A\", \"B\")] = 5` and print it.",
  """
dist = {}
dist[("A", "B")] = 5
print(dist[("A", "B")])
""",
  [(2, 'dist[["A", "B"]] = 5', "A list is mutable, so it's **unhashable** and can't be a key (TypeError). A tuple can: `(\"A\", \"B\")`."),
   (3, 'print(dist[("B", "A")])', "`(\"B\", \"A\")` is a **different** tuple from `(\"A\", \"B\")`: order matters (KeyError).")]),

P("Max by second value", "hard",
  "Print the name with the highest mark: `Cy`.",
  """
marks = [("Zed", 81), ("Bob", 75), ("Cy", 92)]
best = max(marks, key=lambda t: t[1])
print(best[0])
""",
  [(2, "best = max(marks)", "Without `key`, tuples are compared by their **first** item (the name), so `Zed` wins because it comes last alphabetically. Add `key=lambda t: t[1]` to compare the marks."),
   (3, "print(best[1])", "`best[1]` is the **mark** (92). The name is `best[0]`.")]),

P("Nested tuple access", "hard",
  "From `point = ((1, 2), (3, 4))` print the y of the second point: 4.",
  """
point = ((1, 2), (3, 4))
print(point[1][1])
""",
  [(2, "print(point[2][1])", "There are only two inner tuples (indexes 0 and 1), so `point[2]` raises **IndexError**.")]),

P("zip into tuples", "hard",
  "Pair names with ages and print `[('Ada', 36), ('Bob', 41)]`.",
  """
names = ["Ada", "Bob"]
ages = [36, 41]
pairs = list(zip(names, ages))
print(pairs)
""",
  [(3, "pairs = zip(names, ages)", "`zip` returns a lazy **zip object**, so printing it shows `<zip object at …>`. Wrap it in `list(...)`.")]),

P("Tuple comparison", "hard",
  "Check whether version (3, 10) is newer than (3, 9): print `True`.",
  """
new = (3, 10)
old = (3, 9)
print(new > old)
""",
  [(1, 'new = ("3", "10")', "With **strings**, `\"10\" < \"9\"` (text compares character by character: `\"1\" < \"9\"`), so the answer becomes False. Version parts must be numbers."),
   (2, 'old = ("3", "9")', "Same: use the numbers 3 and 9.")]),
]
