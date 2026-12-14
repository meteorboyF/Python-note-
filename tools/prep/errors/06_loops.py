SLUG = "prep-errors-loops"
TITLE = "Loops (for, while, range)"
INTRO = """
Errors in this topic: **`range` stop is excluded** (off-by-one), the counter that never changes (**infinite loop**), accumulators reset inside the loop, printing inside vs after the loop, `break`/`continue` placement, and modifying a list while looping over it.
"""

PROBLEMS = [
P("Print 1 to 5", "basic",
  "Print the numbers 1 to 5, one per line.",
  """
for i in range(1, 6):
    print(i)
""",
  [(1, "for i in range(1, 5)", "Two errors on one line: `range(1, 5)` **stops before 5** (prints 1 to 4), and the `for` line needs a **colon**.")]),

P("Sum 1 to 100", "basic",
  "Print the sum 1 + 2 + … + 100 = 5050.",
  """
total = 0
for i in range(1, 101):
    total += i
print(total)
""",
  [(2, "for i in range(100):", "`range(100)` is 0 to 99, so the sum is 4950. Use `range(1, 101)`."),
   (4, "    print(total)", "Indented, `print` runs **on every pass** (100 lines). It belongs **after** the loop, dedented.")]),

P("Countdown with while", "basic",
  "Print 3, 2, 1 then `Go!`.",
  """
n = 3
while n > 0:
    print(n)
    n -= 1
print("Go!")
""",
  [(4, "    n - 1", "`n - 1` computes a value but **doesn't change `n`**: an infinite loop. Write `n -= 1`.")]),

P("Multiplication table", "basic",
  "Print the 7 times table from 7 × 1 to 7 × 10.",
  """
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
""",
  [(1, "for i in range(1, 10):", "Stops at 9: the stop value is **excluded**. Use 11."),
   (2, 'print(f"7 x {i} = {7 * i}")', "The loop body must be **indented** (IndentationError).")]),

P("Factorial", "basic",
  "Print 5! = 120.",
  """
n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)
""",
  [(2, "fact = 0", "Starting a **product** at 0 makes everything 0. Start at 1."),
   (3, "for i in range(1, n):", "Misses `i = 5`, so it computes 4! = 24. Use `n + 1`.")]),

P("Count vowels", "medium",
  "Print the number of vowels in `programming` (3).",
  """
word = "programming"
count = 0
for ch in word:
    if ch in "aeiou":
        count += 1
print(count)
""",
  [(3, "for ch in word", "Missing **colon** after the `for` header (SyntaxError)."),
   (4, "    count = 0\n    if ch in \"aeiou\":", "Resetting `count = 0` **inside** the loop wipes it each time. Initialise accumulators **before** the loop.")]),

P("Stop at the first negative", "medium",
  "Print numbers until the first negative one: `4 8`.",
  """
nums = [4, 8, -1, 6]
for x in nums:
    if x < 0:
        break
    print(x, end=" ")
""",
  [(4, "        continue", "`continue` only **skips** -1 and goes on to print 6. To stop the loop, use `break`.")]),

P("Skip multiples of 3", "medium",
  "Print 1 to 10 except multiples of 3: `1 2 4 5 7 8 10`.",
  """
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=" ")
""",
  [(3, "        break", "`break` **ends** the whole loop at 3, printing only `1 2`. To skip one value, use `continue`.")]),

P("Reverse a number", "medium",
  "Reverse 1234 into 4321 with a while loop.",
  """
n = 1234
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print(rev)
""",
  [(4, "    rev = rev + n % 10", "Each step must **shift** the previous digits left: `rev * 10 + digit`. Otherwise you just add the digits (10)."),
   (5, "    n /= 10", "`/=` makes `n` a float (123.4, 12.34, …) that never reaches 0 cleanly. Use `//=`.")]),

P("Sum of even numbers in a list", "medium",
  "Print the sum of the even numbers in `[3, 4, 7, 10, 12]`: 26.",
  """
nums = [3, 4, 7, 10, 12]
total = 0
for n in nums:
    if n % 2 == 0:
        total += n
print(total)
""",
  [(3, "for n in range(nums):", "`range()` needs a number, not a list (**TypeError**). Loop over the list directly: `for n in nums`."),
   (5, "        total = n", "`total = n` **overwrites** instead of adding. Use `total += n`.")]),

P("Index and value", "medium",
  "Print `0 a`, `1 b`, `2 c`.",
  """
letters = ["a", "b", "c"]
for i, ch in enumerate(letters):
    print(i, ch)
""",
  [(2, "for i, ch in letters:", "Each item is a single string, so it can't unpack into `i, ch` (**ValueError**). Use `enumerate(letters)` to get (index, item) pairs.")]),

P("Nested loops: triangle", "hard",
  "Print a triangle of stars with 3 rows: `*`, `**`, `***`.",
  """
for row in range(1, 4):
    line = ""
    for col in range(row):
        line += "*"
    print(line)
""",
  [(3, "    for col in range(3):", "The inner loop must depend on `row`. `range(3)` prints three stars on every row."),
   (5, "        print(line)", "Printed inside the inner loop, partial lines appear. Print once per row: dedent it to the outer loop's level.")]),

P("Remove while iterating", "hard",
  "Remove every even number from the list: print `[1, 3, 5]`.",
  """
nums = [1, 2, 4, 3, 6, 5]
nums = [n for n in nums if n % 2 != 0]
print(nums)
""",
  [(2, "for n in nums:\n    if n % 2 == 0:\n        nums.remove(n)", "Removing items **while looping over the same list** shifts the items: the element after each removal is skipped (4 is never checked). Build a new list instead.")]),

P("Prime check", "hard",
  "Print `29 is prime`.",
  """
n = 29
is_prime = n > 1
for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:
        is_prime = False
        break
print(n, "is prime" if is_prime else "is not prime")
""",
  [(3, "for d in range(1, int(n ** 0.5) + 1):", "Starting at 1 is wrong: **every** number is divisible by 1, so nothing is ever prime. Start at 2."),
   (4, "    if n % d = 0:", "`=` can't be used in a condition (SyntaxError). Comparison is `==`.")]),

P("Average until 0", "hard",
  "Read numbers until 0 is typed, then print their average: `20.0`.",
  """
total = 0
count = 0
n = int(input())
while n != 0:
    total += n
    count += 1
    n = int(input())
print(total / count)
""",
  [(4, "while n != 0", "Missing colon (SyntaxError)."),
   (7, "    n = int(input()", "Missing closing bracket (SyntaxError).")],
  stdin="10\n30\n0"),
]
