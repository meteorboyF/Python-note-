# 🐞 Error finding · Variables & data types

Errors in this topic: **naming rules** (no digits first, no spaces, no keywords), **case-sensitive names**, **undefined names**, **mixing `str` and `int`**, **wrong conversions** (`int("3.5")`), quotes, and integer vs float division.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Student record | 2 errors
**Task:** Store a student's name, age and CGPA, then print them on one line.

```python bug
name = "Rahim
age = 21
cgpa = 3.75
print(Name, age, cgpa)
```

Expected output (after fixing):

```text
Rahim 21 3.75
```
:::hint
There are **2** errors. Check lines 1, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: unterminated string literal (detected at line 1) (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `name = "Rahim` | `name = "Rahim"` | The string has no closing quote: **SyntaxError: unterminated string literal**. |
| 4 | `print(Name, age, cgpa)` | `print(name, age, cgpa)` | Python is **case-sensitive**: `Name` was never defined (**NameError**). The variable is `name`. |
:::fixed
```python
name = "Rahim"
age = 21
cgpa = 3.75
print(name, age, cgpa)
```
:::end

:::problem basic | Rectangle area | 3 errors
**Task:** Compute and print the area of a 7 × 4 rectangle.

```python bug
length = 7
2width = 4
area = length x width
print("Area:" area)
```

Expected output (after fixing):

```text
Area: 28
```
:::hint
There are **3** errors. Check lines 2, 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid decimal literal (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `2width = 4` | `width = 4` | A variable name **cannot start with a digit**: SyntaxError. |
| 3 | `area = length x width` | `area = length * width` | `x` isn't an operator. Multiplication is `*`. |
| 4 | `print("Area:" area)` | `print("Area:", area)` | Arguments to `print` must be separated by a **comma**. |
:::fixed
```python
length = 7
width = 4
area = length * width
print("Area:", area)
```
:::end

:::problem basic | Age next year | 2 errors
**Task:** Print `Next year you will be 22` for age 21.

```python bug
age = "21"
next_age = age + 1
print("Next year you will be " + next_age)
```

Expected output (after fixing):

```text
Next year you will be 22
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: can only concatenate str (not "int") to str (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `age = "21"` | `age = 21` | `"21"` is a **string**, so `age + 1` raises TypeError. Store the number `21`. |
| 3 | `print("Next year you will be " + next_age)` | `print("Next year you will be " + str(next_age))` | You can't `+` a string and an int (**TypeError**). Convert with `str(next_age)` (or use an f-string). |
:::fixed
```python
age = 21
next_age = age + 1
print("Next year you will be " + str(next_age))
```
:::end

:::problem basic | Swap two values | 1 error
**Task:** Swap `a` and `b`, then print `a = 9 b = 4`.

```python bug
a = 4
b = 9
a = b
b = a
print("a =", a, "b =", b)
```

Expected output (after fixing):

```text
a = 9 b = 4
```
:::hint
There is **1** error. Check line 3–4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
a = 9 b = 9
```

instead of

```text
a = 9 b = 4
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3–4 | `a = b`<br>`b = a` | `a, b = b, a` | Assigning one after the other **loses** the old value of `a`: both end up 9. Swap in one step with tuple unpacking. |
:::fixed
```python
a = 4
b = 9
a, b = b, a
print("a =", a, "b =", b)
```
:::end

:::problem basic | Average of three marks | 2 errors
**Task:** Print the average of 80, 90 and 70, which is 80.0.

```python bug
m1 = 80
m2 = 90
m3 = 70
avg = m1 + m2 + m3 / 3
print(Avg)
```

Expected output (after fixing):

```text
80.0
```
:::hint
There are **2** errors. Check lines 4, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'Avg' is not defined. Did you mean: 'avg'? (line 5)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `avg = m1 + m2 + m3 / 3` | `avg = (m1 + m2 + m3) / 3` | **Precedence**: `/` happens before `+`, so this computes `80 + 90 + 23.3`. Add brackets around the sum. |
| 5 | `print(Avg)` | `print(avg)` | `Avg` ≠ `avg`: names are case-sensitive (**NameError**). |
:::fixed
```python
m1 = 80
m2 = 90
m3 = 70
avg = (m1 + m2 + m3) / 3
print(avg)
```
:::end

:::problem basic | Keyword as a name | 2 errors
**Task:** Store a class name and a count, then print them.

```python bug
class = "CSE110"
count = 45
print(class, count)
```

Expected output (after fixing):

```text
CSE110 45
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `class = "CSE110"` | `class_name = "CSE110"` | `class` is a **reserved keyword**: you can't use it as a variable name (SyntaxError). Use `class_name`. |
| 3 | `print(class, count)` | `print(class_name, count)` | Same keyword problem when using it. |
:::fixed
```python
class_name = "CSE110"
count = 45
print(class_name, count)
```
:::end

:::problem basic | Total price | 2 errors
**Task:** A pen costs 12.5 taka. Print the price of 4 pens: `Total: 50.0`.

```python bug
price = "12.5"
qty = 4
total = price * Qty
print("Total:", total)
```

Expected output (after fixing):

```text
Total: 50.0
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'Qty' is not defined. Did you mean: 'qty'? (line 3)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `price = "12.5"` | `price = 12.5` | A price in quotes is text. `"12.5" * 4` would *repeat* the string: `12.512.512.512.5`. |
| 3 | `total = price * Qty` | `total = price * qty` | `Qty` isn't defined: the variable is `qty` (**NameError**). |
:::fixed
```python
price = 12.5
qty = 4
total = price * qty
print("Total:", total)
```
:::end

:::problem medium | Convert input-like text | 2 errors
**Task:** Convert the texts `"7"` and `"2.5"` to numbers and print their sum, 9.5.

```python bug
a_text = "7"
b_text = "2.5"
a = int(a_text)
b = int(b_text)
print(a_text + b)
```

Expected output (after fixing):

```text
9.5
```
:::hint
There are **2** errors. Check lines 4, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: invalid literal for int() with base 10: '2.5' (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `b = int(b_text)` | `b = float(b_text)` | `int("2.5")` raises **ValueError**: `int()` only accepts whole-number text. Use `float()`. |
| 5 | `print(a_text + b)` | `print(a + b)` | `a_text` is still the string `"7"`. Use the converted number `a`. |
:::fixed
```python
a_text = "7"
b_text = "2.5"
a = int(a_text)
b = float(b_text)
print(a + b)
```
:::end

:::problem medium | Integer division | 2 errors
**Task:** Split 17 chocolates among 5 friends: print how many each gets (3) and how many are left (2).

```python bug
chocolates = 17
friends = 5
each = chocolates / friends
left = chocolates // friends
print(each, left)
```

Expected output (after fixing):

```text
3 2
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
3.4 3
```

instead of

```text
3 2
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `each = chocolates / friends` | `each = chocolates // friends` | `/` is true division and gives `3.4`. Whole chocolates need **floor division** `//`. |
| 4 | `left = chocolates // friends` | `left = chocolates % friends` | The leftover is the **remainder**: use `%`, not `//`. |
:::fixed
```python
chocolates = 17
friends = 5
each = chocolates // friends
left = chocolates % friends
print(each, left)
```
:::end

:::problem medium | Multiple assignment | 1 error
**Task:** Give `x`, `y`, `z` the values 1, 2, 3 in one line and print their sum, 6.

```python bug
x, y, z = 1, 2
print(x + y + z)
```

Expected output (after fixing):

```text
6
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: not enough values to unpack (expected 3, got 2) (line 1)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `x, y, z = 1, 2` | `x, y, z = 1, 2, 3` | **ValueError: not enough values to unpack**: three names need exactly three values. |
:::fixed
```python
x, y, z = 1, 2, 3
print(x + y + z)
```
:::end

:::problem medium | Type check | 2 errors
**Task:** Print the types of 5, 5.0 and "5": `<class 'int'> <class 'float'> <class 'str'>`.

```python bug
a = 5
b = 5.0
c = '5"
print(type(a), type(b), type(c)
```

Expected output (after fixing):

```text
<class 'int'> <class 'float'> <class 'str'>
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: unterminated string literal (detected at line 3) (line 3)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `c = '5"` | `c = "5"` | The quotes don't match: a string opened with `'` must close with `'` (SyntaxError). |
| 4 | `print(type(a), type(b), type(c)` | `print(type(a), type(b), type(c))` | Missing closing bracket for `print(` (SyntaxError: '(' was never closed). |
:::fixed
```python
a = 5
b = 5.0
c = "5"
print(type(a), type(b), type(c))
```
:::end

:::problem medium | Circle area | 2 errors
**Task:** Print the area of a circle of radius 3 rounded to 2 decimals: `28.27`.

```python bug
r = 3
area = math.pi * r ^ 2
print(round(area, 2))
```

Expected output (after fixing):

```text
28.27
```
:::hint
There are **2** errors. Check lines missing (line 1), 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'math' is not defined. Did you forget to import 'math'? (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| missing (line 1) | *(nothing)* | `import math` | `math` was never imported, so `math.pi` raises **NameError**. Add `import math`. |
| 2 | `area = math.pi * r ^ 2` | `area = math.pi * r ** 2` | `^` is **bitwise XOR**, not power. Power is `**`. (Here `^` with a float even raises TypeError.) |
:::fixed
```python
import math
r = 3
area = math.pi * r ** 2
print(round(area, 2))
```
:::end

:::problem hard | Constants and updates | 2 errors
**Task:** Start with a balance of 1000, add 10% interest, then print `Balance: 1100.0`.

```python bug
balance = 1000
RATE = 10%
balance + balance * RATE
print("Balance:", balance)
```

Expected output (after fixing):

```text
Balance: 1100.0
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `RATE = 10%` | `RATE = 0.10` | `10%` isn't valid Python (SyntaxError). 10 percent is the number `0.10`. |
| 3 | `balance + balance * RATE` | `balance = balance + balance * RATE` | This line computes a value but **never stores it**: `balance` stays 1000. Assign it back: `balance = ...`. |
:::fixed
```python
balance = 1000
RATE = 0.10
balance = balance + balance * RATE
print("Balance:", balance)
```
:::end

:::problem hard | Name with spaces | 2 errors
**Task:** Store a first and last name and print the full name `Ada Lovelace`.

```python bug
first name = "Ada"
last_name = "Lovelace"
full_name = first_name + last_name
print(full_name)
```

Expected output (after fixing):

```text
Ada Lovelace
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `first name = "Ada"` | `first_name = "Ada"` | Variable names **can't contain spaces** (SyntaxError). Use an underscore: `first_name`. |
| 3 | `full_name = first_name + last_name` | `full_name = first_name + " " + last_name` | No space is added between the names: it prints `AdaLovelace`. Join with `" "` in between. |
:::fixed
```python
first_name = "Ada"
last_name = "Lovelace"
full_name = first_name + " " + last_name
print(full_name)
```
:::end

:::problem hard | Seconds to minutes | 3 errors
**Task:** Convert 135 seconds to minutes and seconds and print `2 min 15 sec`.

```python bug
total = 135
minutes = total / 60
seconds = total - 60
print(minutes, "min", second, "sec")
```

Expected output (after fixing):

```text
2 min 15 sec
```
:::hint
There are **3** errors. Check lines 2, 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'second' is not defined. Did you mean: 'seconds'? (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `minutes = total / 60` | `minutes = total // 60` | `/` gives `2.25`. Use `//` for whole minutes. |
| 3 | `seconds = total - 60` | `seconds = total % 60` | The remaining seconds are the **remainder** `total % 60` (15), not `total - 60` (75). |
| 4 | `print(minutes, "min", second, "sec")` | `print(minutes, "min", seconds, "sec")` | `second` isn't defined: the variable is `seconds` (**NameError**). |
:::fixed
```python
total = 135
minutes = total // 60
seconds = total % 60
print(minutes, "min", seconds, "sec")
```
:::end
