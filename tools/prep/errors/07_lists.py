SLUG = "prep-errors-lists"
TITLE = "Lists & tuples"
INTRO = """
Errors in this topic: **index out of range**, `append` vs `extend`, methods that **return `None`** (`sort`, `append`, `reverse`), **aliasing** (`b = a` is not a copy), tuples are **immutable**, the one-element tuple `(5,)`, and `remove`/`pop` confusion.
"""

PROBLEMS = [
P("Add an item", "basic",
  "Add 4 to the list and print `[1, 2, 3, 4]`.",
  """
nums = [1, 2, 3]
nums.append(4)
print(nums)
""",
  [(2, "nums = nums.append(4)", "`append` changes the list **in place and returns `None`**, so this sets `nums` to `None`."),]),

P("Last element", "basic",
  "Print the last element of `[10, 20, 30]`.",
  """
nums = [10, 20, 30]
print(nums[len(nums) - 1])
""",
  [(2, "print(nums[len(nums)])", "Valid indexes are 0 to `len - 1`: `nums[3]` raises **IndexError**. Use `len(nums) - 1` or simply `-1`.")]),

P("Sort a list", "basic",
  "Print `[1, 2, 5, 9]`.",
  """
nums = [5, 2, 9, 1]
nums.sort()
print(nums)
""",
  [(2, "nums = nums.sort()", "`sort()` sorts **in place and returns `None`**. Either call `nums.sort()` alone, or use `nums = sorted(nums)`."),]),

P("Sum and average", "basic",
  "Print the sum (60) and the average (20.0) of `[10, 20, 30]`.",
  """
marks = [10, 20, 30]
total = sum(marks)
print(total, total / len(marks))
""",
  [(1, "marks = [10, 20, 30", "Missing closing square bracket (SyntaxError)."),
   (3, "print(total, total / marks.len())", "Lists have **no `.len()` method** (AttributeError). Use the built-in `len(marks)`.")]),

P("Tuple is immutable", "basic",
  "Change the point (3, 4) to (5, 4) and print it.",
  """
point = (3, 4)
point = (5, point[1])
print(point)
""",
  [(2, "point[0] = 5", "Tuples are **immutable**: item assignment raises **TypeError**. Build a new tuple.")]),

P("Extend vs append", "medium",
  "Join two lists into `[1, 2, 3, 4]`.",
  """
a = [1, 2]
b = [3, 4]
a.extend(b)
print(a)
""",
  [(3, "a.append(b)", "`append` adds the **whole list as one item**: `[1, 2, [3, 4]]`. To add each item, use `extend` (or `a + b`).")]),

P("Copy, not alias", "medium",
  "Make a copy, change the copy, and keep the original: print `[1, 2] [1, 2, 3]`.",
  """
original = [1, 2]
copy = original.copy()
copy.append(3)
print(original, copy)
""",
  [(2, "copy = original", "`=` doesn't copy: both names point to the **same list**, so `original` changes too. Use `.copy()` or `original[:]`.")]),

P("Remove by value", "medium",
  "Remove the value 20 from `[10, 20, 30]`.",
  """
nums = [10, 20, 30]
nums.remove(20)
print(nums)
""",
  [(2, "nums.pop(20)", "`pop(i)` removes by **index**, and index 20 doesn't exist (**IndexError**). `remove(x)` removes by value.")]),

P("Maximum by hand", "medium",
  "Find the largest of `[-7, -42, -3, -18]` without `max()`: -3.",
  """
nums = [-7, -42, -3, -18]
biggest = nums[0]
for n in nums:
    if n > biggest:
        biggest = n
print(biggest)
""",
  [(2, "biggest = 0", "Starting at 0 fails when every number is negative. Start with the **first element**."),
   (5, "        n = biggest", "The assignment is **backwards**: it overwrites the loop variable instead of updating `biggest`.")]),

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

P("Squares with a comprehension", "hard",
  "Print the squares of 1 to 5: `[1, 4, 9, 16, 25]`.",
  """
squares = [x ** 2 for x in range(1, 6)]
print(squares)
""",
  [(1, "squares = [x ** 2 for x in range(5)]", "`range(5)` is 0 to 4, giving `[0, 1, 4, 9, 16]`. Use `range(1, 6)`."),]),

P("Second largest", "hard",
  "Print the second largest unique value of `[4, 9, 9, 2]`: 4.",
  """
nums = [4, 9, 9, 2]
unique = sorted(set(nums))
print(unique[-2])
""",
  [(2, "unique = sorted(nums)", "With the duplicate 9, `sorted(nums)[-2]` is 9 again. Remove duplicates first with `set`."),]),

P("List of lists", "hard",
  "Make a 3 × 3 grid of zeros, set the centre to 1, and print it.",
  """
grid = [[0] * 3 for _ in range(3)]
grid[1][1] = 1
print(grid)
""",
  [(1, "grid = [[0] * 3] * 3", "`* 3` repeats a reference to the **same inner list** three times, so setting one cell changes the whole column. Build each row separately with a comprehension."),]),

P("Reverse and print", "hard",
  "Print `[3, 2, 1]` and then the original reversed in place.",
  """
nums = [1, 2, 3]
nums.reverse()
print(nums)
""",
  [(2, "nums = nums.reverse", "Two errors: without `()` the method is never **called**, and `reverse()` returns `None` anyway. Just call `nums.reverse()`.")]),
]
