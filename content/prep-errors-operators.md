# 🐞 Error finding · Operators & expressions

Errors in this topic: `=` vs `==`, `/` vs `//` vs `%`, `**` vs `^`, **precedence** (brackets), `and`/`or` misuse, comparison chains, `is` vs `==`, and augmented assignment.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Even or odd | 1 error
**Task:** Print whether 7 is even or odd.

```python bug
n = 7
if n % 2 = 0:
    print("even")
else:
    print("odd")
```

Expected output (after fixing):

```text
odd
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='? (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if n % 2 = 0:` | `if n % 2 == 0:` | `=` is **assignment**. Comparing needs `==` (SyntaxError). |
:::fixed
```python
n = 7
if n % 2 == 0:
    print("even")
else:
    print("odd")
```
:::end

:::problem basic | Power | 1 error
**Task:** Print 2 to the power 10, which is 1024.

```python bug
base = 2
exp = 10
print(base ^ exp)
```

Expected output (after fixing):

```text
1024
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
8
```

instead of

```text
1024
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(base ^ exp)` | `print(base ** exp)` | `^` is **bitwise XOR** (2 ^ 10 = 8). Power is `**`. |
:::fixed
```python
base = 2
exp = 10
print(base ** exp)
```
:::end

:::problem basic | Average | 1 error
**Task:** Print the average of 4 and 7, which is 5.5.

```python bug
a = 4
b = 7
print(a + b / 2)
```

Expected output (after fixing):

```text
5.5
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
7.5
```

instead of

```text
5.5
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(a + b / 2)` | `print((a + b) / 2)` | **Precedence**: `/` runs before `+`, so this is `4 + 3.5`. Put the sum in brackets. |
:::fixed
```python
a = 4
b = 7
print((a + b) / 2)
```
:::end

:::problem basic | Last digit | 1 error
**Task:** Print the last digit of 1234, which is 4.

```python bug
n = 1234
print(n / 10)
```

Expected output (after fixing):

```text
4
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
123.4
```

instead of

```text
4
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(n / 10)` | `print(n % 10)` | `n / 10` is `123.4`. The **remainder** after dividing by 10 is the last digit: `%`. |
:::fixed
```python
n = 1234
print(n % 10)
```
:::end

:::problem basic | Increment a counter | 3 errors
**Task:** Increase `count` by 1 three times and print 3.

```python bug
count = 0
count =+ 1
count =+ 1
count++
print(count)
```

Expected output (after fixing):

```text
3
```
:::hint
There are **3** errors. Check lines 2, 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `count =+ 1` | `count += 1` | `=+ 1` means `count = +1`, which just sets it to 1 every time. The operator is `+=`. |
| 3 | `count =+ 1` | `count += 1` | Same mistake. |
| 4 | `count++` | `count += 1` | Python has **no `++` operator** (SyntaxError). Use `count += 1`. |
:::fixed
```python
count = 0
count += 1
count += 1
count += 1
print(count)
```
:::end

:::problem basic | In range | 1 error
**Task:** Print `True` because 15 is between 10 and 20.

```python bug
x = 15
print(10 < x > 20)
```

Expected output (after fixing):

```text
True
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
False
```

instead of

```text
True
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(10 < x > 20)` | `print(10 < x < 20)` | `10 < x > 20` means `10 < x and x > 20`, which is False. A range check is `10 < x < 20`. |
:::fixed
```python
x = 15
print(10 < x < 20)
```
:::end

:::problem medium | Leap year | 1 error
**Task:** Print `True` for 2024: divisible by 4 and not by 100, or divisible by 400.

```python bug
year = 2024
leap = (year % 4 == 0 and year % 100 != 0) or year % 400 = 0
print(leap)
```

Expected output (after fixing):

```text
True
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='? (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `leap = (year % 4 == 0 and year % 100 != 0) or year % 400 = 0` | `leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0` | The last comparison uses `=` instead of `==` (SyntaxError). |
:::fixed
```python
year = 2024
leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(leap)
```
:::end

:::problem medium | Discount | 1 error
**Task:** Apply a 20% discount to 500 and print `400.0`.

```python bug
price = 500
discount = 20
final = price - price * discount // 100
print(final)
```

Expected output (after fixing):

```text
400.0
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
400
```

instead of

```text
400.0
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `final = price - price * discount // 100` | `final = price - price * discount / 100` | `500 * 20 // 100` works here, but `//` **floors** and gives an int (400). The task wants true division and a float (`400.0`). Use `/`. |
:::fixed
```python
price = 500
discount = 20
final = price - price * discount / 100
print(final)
```
:::end

:::problem medium | Absolute difference | 1 error
**Task:** Print the distance between 3 and 10, which is 7.

```python bug
a = 3
b = 10
print(a - b)
```

Expected output (after fixing):

```text
7
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
-7
```

instead of

```text
7
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(a - b)` | `print(abs(a - b))` | `3 - 10` is `-7`. A distance is never negative: use `abs()`. |
:::fixed
```python
a = 3
b = 10
print(abs(a - b))
```
:::end

:::problem medium | Multiple conditions | 1 error
**Task:** Print `ok` if `x` is 5 or 7, otherwise `not ok`. Here x is 6.

```python bug
x = 6
if x == 5 or 7:
    print("ok")
else:
    print("not ok")
```

Expected output (after fixing):

```text
not ok
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
ok
```

instead of

```text
not ok
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if x == 5 or 7:` | `if x == 5 or x == 7:` | `x == 5 or 7` reads as `(x == 5) or 7`, and `7` is **always truthy**, so it's always True. Repeat the comparison: `x == 5 or x == 7` (or `x in (5, 7)`). |
:::fixed
```python
x = 6
if x == 5 or x == 7:
    print("ok")
else:
    print("not ok")
```
:::end

:::problem medium | Compare with None | 1 error
**Task:** Print `missing` when `value` is None.

```python bug
value = None
if value = None:
    print("missing")
```

Expected output (after fixing):

```text
missing
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='? (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if value = None:` | `if value is None:` | `=` is assignment (SyntaxError). The correct check for None is `is None`. |
:::fixed
```python
value = None
if value is None:
    print("missing")
```
:::end

:::problem medium | Celsius to Fahrenheit | 1 error
**Task:** Convert 100 °C to Fahrenheit and print `212.0`.

```python bug
c = 100
f = c * 9 // 5 + 32
print(f)
```

Expected output (after fixing):

```text
212.0
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
212
```

instead of

```text
212.0
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `f = c * 9 // 5 + 32` | `f = c * 9 / 5 + 32` | Floor division is the wrong operator for a formula: it truncates. Use `/` (this also prints an int, 212). |
:::fixed
```python
c = 100
f = c * 9 / 5 + 32
print(f)
```
:::end

:::problem hard | Digit sum of a 3-digit number | 2 errors
**Task:** Print the sum of the digits of 472, which is 13.

```python bug
n = 472
d1 = n / 100
d2 = n % 10 // 10
d3 = n % 10
print(d1 + d2 + d3)
```

Expected output (after fixing):

```text
13
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
6.72
```

instead of

```text
13
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `d1 = n / 100` | `d1 = n // 100` | `472 / 100` is `4.72`. The hundreds digit needs **floor division** `//`. |
| 3 | `d2 = n % 10 // 10` | `d2 = n // 10 % 10` | Wrong order: `472 % 10` is `2` and `2 // 10` is `0`. The tens digit is `n // 10 % 10`. |
:::fixed
```python
n = 472
d1 = n // 100
d2 = n // 10 % 10
d3 = n % 10
print(d1 + d2 + d3)
```
:::end

:::problem hard | Not operator | 1 error
**Task:** Print `allowed` when the user is NOT banned.

```python bug
banned = False
if !banned:
    print("allowed")
```

Expected output (after fixing):

```text
allowed
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if !banned:` | `if not banned:` | Python uses the **word** `not`, not `!` (SyntaxError). |
:::fixed
```python
banned = False
if not banned:
    print("allowed")
```
:::end

:::problem hard | Compound interest | 2 errors
**Task:** Print 1000 × (1 + 0.05)³ rounded to 2 decimals: `1157.63`.

```python bug
p = 1000
r = 0.05
n = 3
amount = p * 1 + r ** n
print(round(amount 2))
```

Expected output (after fixing):

```text
1157.63
```
:::hint
There are **2** errors. Check lines 4, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax. Perhaps you forgot a comma? (line 5)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `amount = p * 1 + r ** n` | `amount = p * (1 + r) ** n` | Missing brackets: this computes `1000 * 1 + 0.05 ** 3`. The growth factor is `(1 + r) ** n`. |
| 5 | `print(round(amount 2))` | `print(round(amount, 2))` | Missing comma between `round`'s arguments (SyntaxError). |
:::fixed
```python
p = 1000
r = 0.05
n = 3
amount = p * (1 + r) ** n
print(round(amount, 2))
```
:::end
