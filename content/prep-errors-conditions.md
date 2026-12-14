# 🐞 Error finding · if / elif / else

Errors in this topic: the **missing colon**, **indentation**, `else if` instead of `elif`, `=` in a condition, the **order of `elif` branches**, overlapping ranges, and `else` with a condition.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Positive or negative | 2 errors
**Task:** Print whether -4 is positive, negative or zero.

```python bug
n = -4
if n > 0
    print("positive")
else if n < 0:
    print("negative")
else:
    print("zero")
```

Expected output (after fixing):

```text
negative
```
:::hint
There are **2** errors. Check lines 2, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if n > 0` | `if n > 0:` | Every `if` / `elif` / `else` line must end with a **colon** (SyntaxError). |
| 4 | `else if n < 0:` | `elif n < 0:` | Python's keyword is **`elif`**, not `else if` (SyntaxError). |
:::fixed
```python
n = -4
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
```
:::end

:::problem basic | Pass or fail | 2 errors
**Task:** Print `pass` for a mark of 55 (pass mark 40).

```python bug
mark = 55
if mark >= 40:
print("pass")
else
    print("fail")
```

Expected output (after fixing):

```text
pass
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndentationError: expected an indented block after 'if' statement on line 2 (line 3)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print("pass")` | `    print("pass")` | The body of an `if` must be **indented** (IndentationError: expected an indented block). |
| 4 | `else` | `else:` | `else` also needs a colon. |
:::fixed
```python
mark = 55
if mark >= 40:
    print("pass")
else:
    print("fail")
```
:::end

:::problem basic | Grade ladder | 2 errors
**Task:** Print the grade for 65: A (≥ 80), B (≥ 70), C (≥ 60), else F.

```python bug
mark = 65
if mark >= 60:
    grade = "A"
elif mark >= 70:
    grade = "B"
elif mark >= 80:
    grade = "C"
else:
    grade = "F"
print(grade)
```

Expected output (after fixing):

```text
C
```
:::hint
There are **2** errors. Check lines 2, 6.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
A
```

instead of

```text
C
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if mark >= 60:` | `if mark >= 80:` | **Order matters**: the first true branch wins. With the cutoffs from low to high (and the letters attached to the wrong cutoffs), 65 passes the first test and gets an A. Check the highest cutoff first. |
| 6 | `elif mark >= 80:` | `elif mark >= 60:` | The cutoffs must go from high to low. |
:::fixed
```python
mark = 65
if mark >= 80:
    grade = "A"
elif mark >= 70:
    grade = "B"
elif mark >= 60:
    grade = "C"
else:
    grade = "F"
print(grade)
```
:::end

:::problem basic | Equality check | 1 error
**Task:** Print `match` when the password is `abc123`.

```python bug
password = "abc123"
if password = "abc123":
    print("match")
```

Expected output (after fixing):

```text
match
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='? (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if password = "abc123":` | `if password == "abc123":` | `=` assigns. Comparison is `==` (SyntaxError). |
:::fixed
```python
password = "abc123"
if password == "abc123":
    print("match")
```
:::end

:::problem basic | Else with a condition | 1 error
**Task:** Print `big` if x > 10, otherwise `small`. Here x = 3.

```python bug
x = 3
if x > 10:
    print("big")
else x <= 10:
    print("small")
```

Expected output (after fixing):

```text
small
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `else x <= 10:` | `else:` | `else` takes **no condition**: it catches everything else (SyntaxError). Use `elif` if you need a condition. |
:::fixed
```python
x = 3
if x > 10:
    print("big")
else:
    print("small")
```
:::end

:::problem medium | Largest of three | 2 errors
**Task:** Print the largest of 4, 9, 2.

```python bug
a, b, c = 4, 9, 2
if a >= b or a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print(Largest)
```

Expected output (after fixing):

```text
9
```
:::hint
There are **2** errors. Check lines 2, 8.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'Largest' is not defined. Did you mean: 'largest'? (line 8)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if a >= b or a >= c:` | `if a >= b and a >= c:` | With `or`, `a` only needs to beat **one** of the others (4 ≥ 2 is True) and wins wrongly. It must beat both: `and`. |
| 8 | `print(Largest)` | `print(largest)` | `Largest` isn't defined (NameError): the variable is `largest`. |
:::fixed
```python
a, b, c = 4, 9, 2
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print(largest)
```
:::end

:::problem medium | Inconsistent indentation | 1 error
**Task:** Print `adult` and `can vote` for age 20.

```python bug
age = 20
if age >= 18:
    print("adult")
      print("can vote")
```

Expected output (after fixing):

```text
adult
can vote
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndentationError: unexpected indent (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `      print("can vote")` | `    print("can vote")` | All lines in a block must use the **same indentation** (IndentationError: unexpected indent). |
:::fixed
```python
age = 20
if age >= 18:
    print("adult")
    print("can vote")
```
:::end

:::problem medium | Range check | 1 error
**Task:** Print `teen` for ages 13 to 19 (inclusive). Here age is 19.

```python bug
age = 19
if 13 < age < 19:
    print("teen")
else:
    print("not teen")
```

Expected output (after fixing):

```text
teen
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
not teen
```

instead of

```text
teen
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if 13 < age < 19:` | `if 13 <= age <= 19:` | Strict `<` **excludes** 13 and 19, but the task says inclusive. Use `<=` on both sides. |
:::fixed
```python
age = 19
if 13 <= age <= 19:
    print("teen")
else:
    print("not teen")
```
:::end

:::problem medium | Nested if | 2 errors
**Task:** Print `free entry` only for students under 12. Here is_student = True, age = 10.

```python bug
is_student = True
age = 10
if is_student:
if age < 12:
        print("free entry"
    else:
        print("half price")
else:
    print("full price")
```

Expected output (after fixing):

```text
free entry
```
:::hint
There are **2** errors. Check lines 4, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndentationError: expected an indented block after 'if' statement on line 3 (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `if age < 12:` | `    if age < 12:` | The inner `if` must be **indented further** than the outer one (IndentationError: expected an indented block). |
| 5 | `        print("free entry"` | `        print("free entry")` | Missing closing bracket (SyntaxError). |
:::fixed
```python
is_student = True
age = 10
if is_student:
    if age < 12:
        print("free entry")
    else:
        print("half price")
else:
    print("full price")
```
:::end

:::problem medium | String comparison | 1 error
**Task:** Print `welcome back` when the user types `Admin` (any capitalisation).

```python bug in:Admin
user = input().strip()
if user == "admin":
    print("welcome back")
else:
    print("who are you?")
```

Input typed by the user: `Admin`

Expected output (after fixing):

```text
welcome back
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
who are you?
```

instead of

```text
welcome back
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if user == "admin":` | `if user.lower() == "admin":` | `"Admin" == "admin"` is False: string comparison is **case-sensitive**. Compare `user.lower()`. |
:::fixed
```python in:Admin
user = input().strip()
if user.lower() == "admin":
    print("welcome back")
else:
    print("who are you?")
```
:::end

:::problem hard | Multiple independent ifs | 2 errors
**Task:** Classify 15: print only `fizzbuzz` (divisible by 3 and 5), not also `fizz` and `buzz`.

```python bug
n = 15
if n % 15 == 0:
    print("fizzbuzz")
if n % 3 == 0:
    print("fizz")
if n % 5 == 0:
    print("buzz")
```

Expected output (after fixing):

```text
fizzbuzz
```
:::hint
There are **2** errors. Check lines 4, 6.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
fizzbuzz
fizz
buzz
```

instead of

```text
fizzbuzz
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `if n % 3 == 0:` | `elif n % 3 == 0:` | Separate `if`s are **all** checked, so 15 also prints `fizz`. Use `elif` so only one branch runs. |
| 6 | `if n % 5 == 0:` | `elif n % 5 == 0:` | Same: use `elif`. |
:::fixed
```python
n = 15
if n % 15 == 0:
    print("fizzbuzz")
elif n % 3 == 0:
    print("fizz")
elif n % 5 == 0:
    print("buzz")
```
:::end

:::problem hard | Empty input check | 1 error
**Task:** Print `empty` when the list has no items.

```python bug
items = []
if items == None:
    print("empty")
else:
    print(len(items), "items")
```

Expected output (after fixing):

```text
empty
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
0 items
```

instead of

```text
empty
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if items == None:` | `if not items:` | An empty list is **not** `None`, so this is False. An empty list is *falsy*: test `if not items:` (or `len(items) == 0`). |
:::fixed
```python
items = []
if not items:
    print("empty")
else:
    print(len(items), "items")
```
:::end

:::problem hard | Ticket price | 2 errors
**Task:** Ticket: under 5 free, 5–17 costs 50, 18+ costs 100. Print the price for age 18.

```python bug
age = 18
if age < 5:
    price = 0
elif age <= 18:
    price = 50
else:
    price = 100
print(Price)
```

Expected output (after fixing):

```text
100
```
:::hint
There are **2** errors. Check lines 4, 8.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'Price' is not defined. Did you mean: 'price'? (line 8)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `elif age <= 18:` | `elif age < 18:` | `<= 18` puts 18-year-olds in the child price (50). 18 is an adult: the boundary is `< 18`. |
| 8 | `print(Price)` | `print(price)` | `Price` isn't defined (NameError). |
:::fixed
```python
age = 18
if age < 5:
    price = 0
elif age < 18:
    price = 50
else:
    price = 100
print(price)
```
:::end

:::problem hard | Ternary expression | 1 error
**Task:** Set `status` to `even`/`odd` in one line for n = 8 and print it.

```python bug
n = 8
status = if n % 2 == 0 "even" else "odd"
print(status)
```

Expected output (after fixing):

```text
even
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `status = if n % 2 == 0 "even" else "odd"` | `status = "even" if n % 2 == 0 else "odd"` | The conditional expression is **`A if condition else B`** (SyntaxError otherwise). |
:::fixed
```python
n = 8
status = "even" if n % 2 == 0 else "odd"
print(status)
```
:::end

:::problem hard | Login attempts | 2 errors
**Task:** Print `locked` after 3 or more failed attempts. Here failed = 3.

```python bug
failed = 3
if failed > 3:
    print("locked")
elif failed > 0:
    print("try again")
else:
print("welcome")
```

Expected output (after fixing):

```text
locked
```
:::hint
There are **2** errors. Check lines 2, 7.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndentationError: expected an indented block after 'else' statement on line 6 (line 7)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if failed > 3:` | `if failed >= 3:` | `> 3` misses exactly 3 attempts (prints `try again`). The task says 3 **or more**: `>= 3`. |
| 7 | `print("welcome")` | `    print("welcome")` | The body of `else` must be **indented** (IndentationError: expected an indented block after 'else'). |
:::fixed
```python
failed = 3
if failed >= 3:
    print("locked")
elif failed > 0:
    print("try again")
else:
    print("welcome")
```
:::end
