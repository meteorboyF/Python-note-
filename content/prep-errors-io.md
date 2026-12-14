# 🐞 Error finding · Input, output & f-strings

Errors in this topic: forgetting that **`input()` always returns a string**, converting at the wrong time, the missing `f` in f-strings, wrong braces, `print` separators, `sep`/`end`, and format specs like `:.2f`.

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

:::problem basic | Greeting with an f-string | 1 error
**Task:** Read a name and print `Hello, Ada!`.

```python bug in:Ada
name = input("Name: ")
print("Hello, {name}!")
```

Input typed by the user: `Ada`

Expected output (after fixing):

```text
Name: Hello, Ada!
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
Name: Hello, {name}!
```

instead of

```text
Name: Hello, Ada!
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print("Hello, {name}!")` | `print(f"Hello, {name}!")` | Without the **`f` prefix**, the braces are printed literally: `Hello, {name}!`. |
:::fixed
```python in:Ada
name = input("Name: ")
print(f"Hello, {name}!")
```
:::end

:::problem basic | Price with two decimals | 1 error
**Task:** Print the price 1234.5 as `Price: 1234.50`.

```python bug
price = 1234.5
print(f"Price: {price:2f}")
```

Expected output (after fixing):

```text
Price: 1234.50
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
Price: 1234.500000
```

instead of

```text
Price: 1234.50
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(f"Price: {price:2f}")` | `print(f"Price: {price:.2f}")` | The format spec needs a **dot** for decimals: `:.2f`. `:2f` means *width* 2, giving `1234.500000`. |
:::fixed
```python
price = 1234.5
print(f"Price: {price:.2f}")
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

:::problem basic | Print on one line | 1 error
**Task:** Print `1-2-3` and then `done` on the same line: `1-2-3 done`.

```python bug
print(1, 2, 3, sep="-")
print("done")
```

Expected output (after fixing):

```text
1-2-3 done
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
1-2-3
done
```

instead of

```text
1-2-3 done
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `print(1, 2, 3, sep="-")` | `print(1, 2, 3, sep="-", end=" ")` | Without `end=" "`, print ends with a newline, so `done` goes onto the next line. |
:::fixed
```python
print(1, 2, 3, sep="-", end=" ")
print("done")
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

:::problem medium | Percentage format | 1 error
**Task:** Print 0.256 as a percentage with one decimal: `Score: 25.6%`.

```python bug
score = 0.256
print(f"Score: {score:.1}%")
```

Expected output (after fixing):

```text
Score: 25.6%
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
Score: 0.3%
```

instead of

```text
Score: 25.6%
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(f"Score: {score:.1}%")` | `print(f"Score: {score:.1%}")` | `:.1` means one significant digit (`0.3`), and the `%` outside the braces is just text. The **percent format** is `:.1%` inside the braces (it multiplies by 100). |
:::fixed
```python
score = 0.256
print(f"Score: {score:.1%}")
```
:::end

:::problem medium | Quotes inside an f-string | 1 error
**Task:** Print `Nadia lives in Dhaka` from a dictionary.

```python bug
user = {"name": "Nadia", "city": "Dhaka"}
print(f"{user[name]} lives in {user[city]}")
```

Expected output (after fixing):

```text
Nadia lives in Dhaka
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'name' is not defined (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(f"{user[name]} lives in {user[city]}")` | `print(f"{user['name']} lives in {user['city']}")` | Inside the braces this is normal Python: `user[name]` looks for a **variable** called `name` (NameError). Dictionary keys need quotes, and inside a `"..."` f-string use the other quote type: `user['name']`. |
:::fixed
```python
user = {"name": "Nadia", "city": "Dhaka"}
print(f"{user['name']} lives in {user['city']}")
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

:::problem hard | Aligned table row | 1 error
**Task:** Print the name left-aligned in 10 characters and the marks right-aligned in 5: `Ada          91`.

```python bug
name, mark = "Ada", 91
print(f"{name:>10}{mark:<5}")
```

Expected output (after fixing):

```text
Ada          91
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
       Ada91
```

instead of

```text
Ada          91
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(f"{name:>10}{mark:<5}")` | `print(f"{name:<10}{mark:>5}")` | The alignment signs are swapped: `<` is **left**-align and `>` is **right**-align. |
:::fixed
```python
name, mark = "Ada", 91
print(f"{name:<10}{mark:>5}")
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

:::problem hard | Debug print | 2 errors
**Task:** Print `x = 42` and `y = 7.50` using f-strings.

```python bug
x = 42
y = 7.5
print(f"x = {X}")
print(f"y = {y:.2d}")
```

Expected output (after fixing):

```text
x = 42
y = 7.50
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'X' is not defined. Did you mean: 'x'? (line 3)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(f"x = {X}")` | `print(f"{x = }")` | `X` (capital) isn't defined: names are case-sensitive (**NameError**). The debug form `f"{x = }"` prints both the name and the value. |
| 4 | `print(f"y = {y:.2d}")` | `print(f"y = {y:.2f}")` | `d` is the format code for **integers**: using it on a float raises **ValueError**. Use `f` for decimals. |
:::fixed
```python
x = 42
y = 7.5
print(f"{x = }")
print(f"y = {y:.2f}")
```
:::end
