# 🐞 Error finding · Loops (for, while, range)

Errors in this topic: **`range` stop is excluded** (off-by-one), the counter that never changes (**infinite loop**), accumulators reset inside the loop, printing inside vs after the loop, `break`/`continue` placement, and modifying a list while looping over it.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Print 1 to 5 | 1 error
**Task:** Print the numbers 1 to 5, one per line.

```python bug
for i in range(1, 5)
    print(i)
```

Expected output (after fixing):

```text
1
2
3
4
5
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `for i in range(1, 5)` | `for i in range(1, 6):` | Two errors on one line: `range(1, 5)` **stops before 5** (prints 1 to 4), and the `for` line needs a **colon**. |
:::fixed
```python
for i in range(1, 6):
    print(i)
```
:::end

:::problem basic | Sum 1 to 100 | 2 errors
**Task:** Print the sum 1 + 2 + … + 100 = 5050.

```python bug
total = 0
for i in range(100):
    total += i
    print(total)
```

Expected output (after fixing):

```text
5050
```
:::hint
There are **2** errors. Check lines 2, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
0
1
3
6
10
15
… (94 more lines)
```

instead of

```text
5050
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `for i in range(100):` | `for i in range(1, 101):` | `range(100)` is 0 to 99, so the sum is 4950. Use `range(1, 101)`. |
| 4 | `    print(total)` | `print(total)` | Indented, `print` runs **on every pass** (100 lines). It belongs **after** the loop, dedented. |
:::fixed
```python
total = 0
for i in range(1, 101):
    total += i
print(total)
```
:::end

:::problem basic | Countdown with while | 1 error
**Task:** Print 3, 2, 1 then `Go!`.

```python bug
n = 3
while n > 0:
    print(n)
    n - 1
print("Go!")
```

Expected output (after fixing):

```text
3
2
1
Go!
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It **never finishes** (an infinite loop).

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `    n - 1` | `    n -= 1` | `n - 1` computes a value but **doesn't change `n`**: an infinite loop. Write `n -= 1`. |
:::fixed
```python
n = 3
while n > 0:
    print(n)
    n -= 1
print("Go!")
```
:::end

:::problem basic | Multiplication table | 2 errors
**Task:** Print the 7 times table from 7 × 1 to 7 × 10.

```python bug
for i in range(1, 10):
print(f"7 x {i} = {7 * i}")
```

Expected output (after fixing):

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```
:::hint
There are **2** errors. Check lines 1, 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndentationError: expected an indented block after 'for' statement on line 1 (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `for i in range(1, 10):` | `for i in range(1, 11):` | Stops at 9: the stop value is **excluded**. Use 11. |
| 2 | `print(f"7 x {i} = {7 * i}")` | `    print(f"7 x {i} = {7 * i}")` | The loop body must be **indented** (IndentationError). |
:::fixed
```python
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
```
:::end

:::problem basic | Factorial | 2 errors
**Task:** Print 5! = 120.

```python bug
n = 5
fact = 0
for i in range(1, n):
    fact *= i
print(fact)
```

Expected output (after fixing):

```text
120
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
0
```

instead of

```text
120
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `fact = 0` | `fact = 1` | Starting a **product** at 0 makes everything 0. Start at 1. |
| 3 | `for i in range(1, n):` | `for i in range(1, n + 1):` | Misses `i = 5`, so it computes 4! = 24. Use `n + 1`. |
:::fixed
```python
n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)
```
:::end

:::problem medium | Count vowels | 2 errors
**Task:** Print the number of vowels in `programming` (3).

```python bug
word = "programming"
count = 0
for ch in word
    count = 0
    if ch in "aeiou":
        count += 1
print(count)
```

Expected output (after fixing):

```text
3
```
:::hint
There are **2** errors. Check lines 3, 4–5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 3)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `for ch in word` | `for ch in word:` | Missing **colon** after the `for` header (SyntaxError). |
| 4–5 | `    count = 0`<br>`    if ch in "aeiou":` | `    if ch in "aeiou":` | Resetting `count = 0` **inside** the loop wipes it each time. Initialise accumulators **before** the loop. |
:::fixed
```python
word = "programming"
count = 0
for ch in word:
    if ch in "aeiou":
        count += 1
print(count)
```
:::end

:::problem medium | Stop at the first negative | 1 error
**Task:** Print numbers until the first negative one: `4 8`.

```python bug
nums = [4, 8, -1, 6]
for x in nums:
    if x < 0:
        continue
    print(x, end=" ")
```

Expected output (after fixing):

```text
4 8
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
4 8 6
```

instead of

```text
4 8
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `        continue` | `        break` | `continue` only **skips** -1 and goes on to print 6. To stop the loop, use `break`. |
:::fixed
```python
nums = [4, 8, -1, 6]
for x in nums:
    if x < 0:
        break
    print(x, end=" ")
```
:::end

:::problem medium | Skip multiples of 3 | 1 error
**Task:** Print 1 to 10 except multiples of 3: `1 2 4 5 7 8 10`.

```python bug
for i in range(1, 11):
    if i % 3 == 0:
        break
    print(i, end=" ")
```

Expected output (after fixing):

```text
1 2 4 5 7 8 10
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
1 2
```

instead of

```text
1 2 4 5 7 8 10
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `        break` | `        continue` | `break` **ends** the whole loop at 3, printing only `1 2`. To skip one value, use `continue`. |
:::fixed
```python
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=" ")
```
:::end

:::problem medium | Reverse a number | 2 errors
**Task:** Reverse 1234 into 4321 with a while loop.

```python bug
n = 1234
rev = 0
while n > 0:
    rev = rev + n % 10
    n /= 10
print(rev)
```

Expected output (after fixing):

```text
4321
```
:::hint
There are **2** errors. Check lines 4, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
11.111111111111116
```

instead of

```text
4321
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `    rev = rev + n % 10` | `    rev = rev * 10 + n % 10` | Each step must **shift** the previous digits left: `rev * 10 + digit`. Otherwise you just add the digits (10). |
| 5 | `    n /= 10` | `    n //= 10` | `/=` makes `n` a float (123.4, 12.34, …) that never reaches 0 cleanly. Use `//=`. |
:::fixed
```python
n = 1234
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print(rev)
```
:::end

:::problem medium | Sum of even numbers in a list | 2 errors
**Task:** Print the sum of the even numbers in `[3, 4, 7, 10, 12]`: 26.

```python bug
nums = [3, 4, 7, 10, 12]
total = 0
for n in range(nums):
    if n % 2 == 0:
        total = n
print(total)
```

Expected output (after fixing):

```text
26
```
:::hint
There are **2** errors. Check lines 3, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: 'list' object cannot be interpreted as an integer (line 3)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `for n in range(nums):` | `for n in nums:` | `range()` needs a number, not a list (**TypeError**). Loop over the list directly: `for n in nums`. |
| 5 | `        total = n` | `        total += n` | `total = n` **overwrites** instead of adding. Use `total += n`. |
:::fixed
```python
nums = [3, 4, 7, 10, 12]
total = 0
for n in nums:
    if n % 2 == 0:
        total += n
print(total)
```
:::end

:::problem medium | Index and value | 1 error
**Task:** Print `0 a`, `1 b`, `2 c`.

```python bug
letters = ["a", "b", "c"]
for i, ch in letters:
    print(i, ch)
```

Expected output (after fixing):

```text
0 a
1 b
2 c
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: not enough values to unpack (expected 2, got 1) (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `for i, ch in letters:` | `for i, ch in enumerate(letters):` | Each item is a single string, so it can't unpack into `i, ch` (**ValueError**). Use `enumerate(letters)` to get (index, item) pairs. |
:::fixed
```python
letters = ["a", "b", "c"]
for i, ch in enumerate(letters):
    print(i, ch)
```
:::end

:::problem hard | Nested loops: triangle | 2 errors
**Task:** Print a triangle of stars with 3 rows: `*`, `**`, `***`.

```python bug
for row in range(1, 4):
    line = ""
    for col in range(3):
        line += "*"
        print(line)
```

Expected output (after fixing):

```text
*
**
***
```
:::hint
There are **2** errors. Check lines 3, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
*
**
***
*
**
***
… (3 more lines)
```

instead of

```text
*
**
***
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `    for col in range(3):` | `    for col in range(row):` | The inner loop must depend on `row`. `range(3)` prints three stars on every row. |
| 5 | `        print(line)` | `    print(line)` | Printed inside the inner loop, partial lines appear. Print once per row: dedent it to the outer loop's level. |
:::fixed
```python
for row in range(1, 4):
    line = ""
    for col in range(row):
        line += "*"
    print(line)
```
:::end

:::problem hard | Remove while iterating | 1 error
**Task:** Remove every even number from the list: print `[1, 3, 5]`.

```python bug
nums = [1, 2, 4, 3, 6, 5]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
```

Expected output (after fixing):

```text
[1, 3, 5]
```
:::hint
There is **1** error. Check line 2–4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
[1, 4, 3, 5]
```

instead of

```text
[1, 3, 5]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2–4 | `for n in nums:`<br>`    if n % 2 == 0:`<br>`        nums.remove(n)` | `nums = [n for n in nums if n % 2 != 0]` | Removing items **while looping over the same list** shifts the items: the element after each removal is skipped (4 is never checked). Build a new list instead. |
:::fixed
```python
nums = [1, 2, 4, 3, 6, 5]
nums = [n for n in nums if n % 2 != 0]
print(nums)
```
:::end

:::problem hard | Prime check | 2 errors
**Task:** Print `29 is prime`.

```python bug
n = 29
is_prime = n > 1
for d in range(1, int(n ** 0.5) + 1):
    if n % d = 0:
        is_prime = False
        break
print(n, "is prime" if is_prime else "is not prime")
```

Expected output (after fixing):

```text
29 is prime
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='? (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `for d in range(1, int(n ** 0.5) + 1):` | `for d in range(2, int(n ** 0.5) + 1):` | Starting at 1 is wrong: **every** number is divisible by 1, so nothing is ever prime. Start at 2. |
| 4 | `    if n % d = 0:` | `    if n % d == 0:` | `=` can't be used in a condition (SyntaxError). Comparison is `==`. |
:::fixed
```python
n = 29
is_prime = n > 1
for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:
        is_prime = False
        break
print(n, "is prime" if is_prime else "is not prime")
```
:::end

:::problem hard | Average until 0 | 2 errors
**Task:** Read numbers until 0 is typed, then print their average: `20.0`.

```python bug in:10;30;0
total = 0
count = 0
n = int(input())
while n != 0
    total += n
    count += 1
    n = int(input()
print(total / count)
```

Input typed by the user: `10` `30` `0`

Expected output (after fixing):

```text
20.0
```
:::hint
There are **2** errors. Check lines 4, 7.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `while n != 0` | `while n != 0:` | Missing colon (SyntaxError). |
| 7 | `    n = int(input()` | `    n = int(input())` | Missing closing bracket (SyntaxError). |
:::fixed
```python in:10;30;0
total = 0
count = 0
n = int(input())
while n != 0:
    total += n
    count += 1
    n = int(input())
print(total / count)
```
:::end
