# 🐞 Error finding · Input (reading what the user types)

Errors in this topic: **`input()` always returns a string**, converting at the wrong time (or never), `int()` on decimal text, reading several values from one line (`split`, `map`), stripping spaces, and sentinel loops that never read the next line.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Add two numbers | 2 errors
**Task:** Read two whole numbers and print their sum.

```python bug in:3;4
a = input("First: ")
b = input("Second: ")
print("Sum:", a + b)
```

Input typed by the user: `3` `4`

Expected output (after fixing):

```text
First: Second: Sum: 7
```
:::hint
There are **2** errors. Check lines 1, 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
First: Second: Sum: 34
```

instead of

```text
First: Second: Sum: 7
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `a = input("First: ")` | `a = int(input("First: "))` | `input()` returns a **string**: `"3" + "4"` is `"34"`, not 7. Convert with `int()`. |
| 2 | `b = input("Second: ")` | `b = int(input("Second: "))` | Same: convert the second input too. |
:::fixed
```python in:3;4
a = int(input("First: "))
b = int(input("Second: "))
print("Sum:", a + b)
```
:::end

:::problem basic | Age in 5 years | 2 errors
**Task:** Read an age and print `In 5 years you will be 26`.

```python bug in:21
age = input("Age: ")
print("In 5 years you will be" age + 5)
```

Input typed by the user: `21`

Expected output (after fixing):

```text
Age: In 5 years you will be 26
```
:::hint
There are **2** errors. Check lines 1, 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax. Perhaps you forgot a comma? (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `age = input("Age: ")` | `age = int(input("Age: "))` | `age` is text, so `age + 5` raises **TypeError**. Convert with `int()`. |
| 2 | `print("In 5 years you will be" age + 5)` | `print("In 5 years you will be", age + 5)` | A **comma** is needed between the two print arguments (SyntaxError). |
:::fixed
```python in:21
age = int(input("Age: "))
print("In 5 years you will be", age + 5)
```
:::end

:::problem basic | Name and age | 2 errors
**Task:** Read a name and an age, then print `Ada is 36 years old`.

```python bug in:Ada;36
name = input("Name: "
age = int(input("Age: "))
print(name + " is " + age + " years old")
```

Input typed by the user: `Ada` `36`

Expected output (after fixing):

```text
Name: Age: Ada is 36 years old
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: '(' was never closed (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `name = input("Name: "` | `name = input("Name: ")` | The closing bracket is missing (SyntaxError). |
| 3 | `print(name + " is " + age + " years old")` | `print(name, "is", age, "years old")` | `age` is an int, and `+` can't join a str and an int (**TypeError**). Use commas in `print` (or an f-string, or `str(age)`). |
:::fixed
```python in:Ada;36
name = input("Name: ")
age = int(input("Age: "))
print(name, "is", age, "years old")
```
:::end

:::problem basic | Average of three inputs | 2 errors
**Task:** Read three marks (one per line) and print their average, `80.0`.

```python bug in:70;90;80
a = float(input())
b = input()
c = float(input())
print(a + b + c / 3)
```

Input typed by the user: `70` `90` `80`

Expected output (after fixing):

```text
80.0
```
:::hint
There are **2** errors. Check lines 2, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +: 'float' and 'str' (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `b = input()` | `b = float(input())` | `b` stays a string, so `a + b` raises TypeError. Convert every input. |
| 4 | `print(a + b + c / 3)` | `print((a + b + c) / 3)` | Precedence: only `c` is divided by 3. Put the sum in brackets. |
:::fixed
```python in:70;90;80
a = float(input())
b = float(input())
c = float(input())
print((a + b + c) / 3)
```
:::end

:::problem basic | Read a list of names | 1 error
**Task:** The user types `Ada, Bob, Cy`. Print the names as a list without spaces: `['Ada', 'Bob', 'Cy']`.

```python bug in:Ada,+Bob,+Cy
names = input().split()
print(names)
```

Input typed by the user: `Ada, Bob, Cy`

Expected output (after fixing):

```text
['Ada', 'Bob', 'Cy']
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
['Ada,', 'Bob,', 'Cy']
```

instead of

```text
['Ada', 'Bob', 'Cy']
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `names = input().split()` | `names = [n.strip() for n in input().split(",")]` | `split()` with no argument splits on **spaces**, so the commas stay attached: `['Ada,', 'Bob,', 'Cy']`. Split on `","` and strip each piece. |
:::fixed
```python in:Ada,+Bob,+Cy
names = [n.strip() for n in input().split(",")]
print(names)
```
:::end

:::problem medium | Rectangle from input | 2 errors
**Task:** Read the length and width as decimals and print `Area = 7.5`.

```python bug in:2.5;3
length = int(input())
width = float(input())
area = length * width
print(f"Area = (area)")
```

Input typed by the user: `2.5` `3`

Expected output (after fixing):

```text
Area = 7.5
```
:::hint
There are **2** errors. Check lines 1, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: invalid literal for int() with base 10: '2.5' (line 1)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `length = int(input())` | `length = float(input())` | `int("2.5")` raises **ValueError**. Use `float()` for decimal input. |
| 4 | `print(f"Area = (area)")` | `print(f"Area = {area}")` | f-string placeholders use **curly braces** `{}`, not round brackets. |
:::fixed
```python in:2.5;3
length = float(input())
width = float(input())
area = length * width
print(f"Area = {area}")
```
:::end

:::problem medium | Two numbers on one line | 2 errors
**Task:** The user types `10 20` on one line. Print their product, 200.

```python bug in:10+20
a, b = input()
a, b = int(a), int(b)
print(a * b
```

Input typed by the user: `10 20`

Expected output (after fixing):

```text
200
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: '(' was never closed (line 3)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `a, b = input()` | `a, b = input().split()` | `input()` returns one string. Unpacking `"10 20"` into two names fails (**ValueError: too many values to unpack**). Split it first. |
| 3 | `print(a * b` | `print(a * b)` | The closing bracket is missing (SyntaxError). |
:::fixed
```python in:10+20
a, b = input().split()
a, b = int(a), int(b)
print(a * b)
```
:::end

:::problem medium | Sum of a line of numbers | 1 error
**Task:** The user types `4 8 15`. Print the total, 27.

```python bug in:4+8+15
nums = input().split()
print(sum(nums))
```

Input typed by the user: `4 8 15`

Expected output (after fixing):

```text
27
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +: 'int' and 'str' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `nums = input().split()` | `nums = list(map(int, input().split()))` | This gives a list of **strings** `['4', '8', '15']`, and `sum` can't add strings (TypeError). Convert each with `map(int, ...)`. |
:::fixed
```python in:4+8+15
nums = list(map(int, input().split()))
print(sum(nums))
```
:::end

:::problem medium | Yes / no answer | 1 error
**Task:** The user types ` YES `. Print `continuing` if the answer is yes (any case, any spaces).

```python bug in:+YES+
answer = input()
if answer == "yes":
    print("continuing")
else:
    print("stopping")
```

Input typed by the user: ` YES `

Expected output (after fixing):

```text
continuing
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
stopping
```

instead of

```text
continuing
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `answer = input()` | `answer = input().strip().lower()` | `" YES "` doesn't equal `"yes"`. Normalise first with `.strip().lower()`. |
:::fixed
```python in:+YES+
answer = input().strip().lower()
if answer == "yes":
    print("continuing")
else:
    print("stopping")
```
:::end

:::problem medium | Convert once | 1 error
**Task:** Read a number n and print n squared and n doubled: `49 14`.

```python bug in:7
n = input()
print(n * n, n * 2)
```

Input typed by the user: `7`

Expected output (after fixing):

```text
49 14
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: can't multiply sequence by non-int of type 'str' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `n = input()` | `n = int(input())` | `"7" * "7"` raises TypeError (you can't multiply two strings), and `"7" * 2` would print `77`. Convert once, right when you read it. |
:::fixed
```python in:7
n = int(input())
print(n * n, n * 2)
```
:::end

:::problem medium | Input inside a loop | 2 errors
**Task:** Read 3 numbers (one per line) and print their total, 60.

```python bug in:10;20;30
total = 0
for i in range(3):
x = int(input())
    total = x
print(total)
```

Input typed by the user: `10` `20` `30`

Expected output (after fixing):

```text
60
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndentationError: expected an indented block after 'for' statement on line 2 (line 3)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `x = int(input())` | `    x = int(input())` | Inside the `for` body, the line must be **indented** (IndentationError). |
| 4 | `    total = x` | `    total += x` | `total = x` replaces the total each time, so only the last number survives. Use `+=`. |
:::fixed
```python in:10;20;30
total = 0
for i in range(3):
    x = int(input())
    total += x
print(total)
```
:::end

:::problem medium | Width and height on one line | 1 error
**Task:** The user types `4 2.5`. Print the area, `10.0`.

```python bug in:4+2.5
w, h = map(int, input().split())
print(w * h)
```

Input typed by the user: `4 2.5`

Expected output (after fixing):

```text
10.0
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: invalid literal for int() with base 10: '2.5' (line 1)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `w, h = map(int, input().split())` | `w, h = map(float, input().split())` | `int("2.5")` raises ValueError. Decimal input needs `float`. |
:::fixed
```python in:4+2.5
w, h = map(float, input().split())
print(w * h)
```
:::end

:::problem hard | Bill with tip | 2 errors
**Task:** Read the bill (1850) and the tip percent (10). Print `Total: 2,035.00`.

```python bug in:1850;10
bill = float(input("Bill: "))
tip = float(input("Tip %: "))
total = bill + bill * tip
print("Total: {total:,.2f}")
```

Input typed by the user: `1850` `10`

Expected output (after fixing):

```text
Bill: Tip %: Total: 2,035.00
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
Bill: Tip %: Total: {total:,.2f}
```

instead of

```text
Bill: Tip %: Total: 2,035.00
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `total = bill + bill * tip` | `total = bill + bill * tip / 100` | The tip is a **percentage**: divide by 100, or the total becomes 20,350. |
| 4 | `print("Total: {total:,.2f}")` | `print(f"Total: {total:,.2f}")` | The **`f` prefix** is missing, so the placeholder is printed literally. |
:::fixed
```python in:1850;10
bill = float(input("Bill: "))
tip = float(input("Tip %: "))
total = bill + bill * tip / 100
print(f"Total: {total:,.2f}")
```
:::end

:::problem hard | Read until done | 2 errors
**Task:** Read scores until the user types `done`, then print the count and the total: `3 49`.

```python bug in:12;7;30;done
total = 0
count = 0
line = input()
while line != "done":
    total += line
    count += 1
print(count, total)
```

Input typed by the user: `12` `7` `30` `done`

Expected output (after fixing):

```text
3 49
```
:::hint
There are **2** errors. Check lines 5, missing (line 7).
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +=: 'int' and 'str' (line 5)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 5 | `    total += line` | `    total += int(line)` | `line` is a **string**: `0 += "12"` raises TypeError. Convert with `int(line)`. |
| missing (line 7) | *(nothing)* | `    line = input()` | Without reading the next line, `line` never changes: an **infinite loop**. |
:::fixed
```python in:12;7;30;done
total = 0
count = 0
line = input()
while line != "done":
    total += int(line)
    count += 1
    line = input()
print(count, total)
```
:::end

:::problem hard | Menu choice | 1 error
**Task:** Read a menu choice and print `You picked tea` for 1, `You picked coffee` for 2.

```python bug in:2
choice = input("1) tea  2) coffee: ")
if choice == 1:
    print("You picked tea")
elif choice == 2:
    print("You picked coffee")
else:
    print("Unknown choice")
```

Input typed by the user: `2`

Expected output (after fixing):

```text
1) tea  2) coffee: You picked coffee
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
1) tea  2) coffee: Unknown choice
```

instead of

```text
1) tea  2) coffee: You picked coffee
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `choice = input("1) tea  2) coffee: ")` | `choice = int(input("1) tea  2) coffee: "))` | `input` gives the string `"2"`, and `"2" == 2` is **False**, so every choice falls into `else`. Convert with `int()` (or compare with `"2"`). |
:::fixed
```python in:2
choice = int(input("1) tea  2) coffee: "))
if choice == 1:
    print("You picked tea")
elif choice == 2:
    print("You picked coffee")
else:
    print("Unknown choice")
```
:::end
