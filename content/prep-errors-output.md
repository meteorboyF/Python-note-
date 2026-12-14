# 🐞 Error finding · Output: print & f-strings

Errors in this topic: `print` separators (`sep`, `end`), joining text and numbers with `+`, the **missing `f`** in f-strings, wrong braces, format specs (`:.2f`, `:>10`, `:.1%`), and `print` returning `None`.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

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

:::problem basic | Join text and a number | 1 error
**Task:** Print `Total: 50`.

```python bug
total = 50
print("Total: " + total)
```

Expected output (after fixing):

```text
Total: 50
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: can only concatenate str (not "int") to str (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print("Total: " + total)` | `print("Total: " + str(total))` | You can't `+` a string and an int (**TypeError**). Use `str(total)`, a comma, or an f-string. |
:::fixed
```python
total = 50
print("Total: " + str(total))
```
:::end

:::problem basic | Separator | 1 error
**Task:** Print the date as `14/12/2026`.

```python bug
d, m, y = 14, 12, 2026
print(d, m, y, sep=/)
```

Expected output (after fixing):

```text
14/12/2026
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(d, m, y, sep=/)` | `print(d, m, y, sep="/")` | The separator must be a **string**: `sep="/"` (SyntaxError). |
:::fixed
```python
d, m, y = 14, 12, 2026
print(d, m, y, sep="/")
```
:::end

:::problem basic | Missing f | 1 error
**Task:** Print `Area = 12` using an f-string.

```python bug
w, h = 3, 4
print("Area = {w * h}")
```

Expected output (after fixing):

```text
Area = 12
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
Area = {w * h}
```

instead of

```text
Area = 12
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print("Area = {w * h}")` | `print(f"Area = {w * h}")` | Without the `f` prefix the braces are printed as they are: `Area = {w * h}`. |
:::fixed
```python
w, h = 3, 4
print(f"Area = {w * h}")
```
:::end

:::problem basic | Print returns None | 1 error
**Task:** Store `double(4)` and print it: 8.

```python bug
def double(x):
    print(x * 2)

result = double(4)
print(result)
```

Expected output (after fixing):

```text
8
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
8
None
```

instead of

```text
8
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `    print(x * 2)` | `    return x * 2` | `print` only shows the value. The function then returns **None**, so `result` is None and the last line prints `None` (after an `8`). Use `return`. |
:::fixed
```python
def double(x):
    return x * 2

result = double(4)
print(result)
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

:::problem medium | Several lines with one print | 1 error
**Task:** Print `Ada`, `Bob`, `Cy` on separate lines with a single `print`.

```python bug
names = ["Ada", "Bob", "Cy"]
print(names)
```

Expected output (after fixing):

```text
Ada
Bob
Cy
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
['Ada', 'Bob', 'Cy']
```

instead of

```text
Ada
Bob
Cy
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(names)` | `print(*names, sep="\n")` | This prints the **list** `['Ada', 'Bob', 'Cy']`. Unpack it with `*names` and separate with a newline. |
:::fixed
```python
names = ["Ada", "Bob", "Cy"]
print(*names, sep="\n")
```
:::end

:::problem medium | Round for display | 1 error
**Task:** Print 12.3456 with two decimals: `12.35`.

```python bug
x = 12.3456
print(f"{x:.2}")
```

Expected output (after fixing):

```text
12.35
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
1.2e+01
```

instead of

```text
12.35
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(f"{x:.2}")` | `print(f"{x:.2f}")` | `:.2` means 2 **significant digits**, so it prints `12`. A fixed number of decimal places needs the `f` type: `:.2f`. |
:::fixed
```python
x = 12.3456
print(f"{x:.2f}")
```
:::end

:::problem medium | Right-aligned numbers | 1 error
**Task:** Print 7 and 123 right-aligned in width 5: `    7` and `  123`.

```python bug
for n in [7, 123]:
    print(f"{n:5<}")
```

Expected output (after fixing):

```text
    7
  123
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
7
123
```

instead of

```text
    7
  123
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `    print(f"{n:5<}")` | `    print(f"{n:>5}")` | The fill and alignment are in the wrong order: the format is `[fill]align width`, so `:>5` (or `:5` for numbers). `5<` means *fill with 5s, left-aligned*, which is invalid here (ValueError). |
:::fixed
```python
for n in [7, 123]:
    print(f"{n:>5}")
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

:::problem hard | Thousands separator | 1 error
**Task:** Print 1234567.891 as `1,234,567.89`.

```python bug
amount = 1234567.891
print(f"{amount:.2f,}")
```

Expected output (after fixing):

```text
1,234,567.89
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: Invalid format specifier '.2f,' for object of type 'float' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(f"{amount:.2f,}")` | `print(f"{amount:,.2f}")` | The comma must come **before** the precision: `:,.2f` (ValueError: invalid format specifier). |
:::fixed
```python
amount = 1234567.891
print(f"{amount:,.2f}")
```
:::end
