# 🐞 Error finding · Functions

Errors in this topic: **`print` instead of `return`**, missing `return` (gives `None`), calling before defining, wrong number of arguments, **local vs global** scope (`UnboundLocalError`), the **mutable default argument**, recursion without a base case, and default parameters before non-default ones.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Square function | 2 errors
**Task:** Define `square(n)` and print `square(4) + 1` = 17.

```python bug
def square(n)
    print(n * n)

print(square(4) + 1)
```

Expected output (after fixing):

```text
17
```
:::hint
There are **2** errors. Check lines 1, 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `def square(n)` | `def square(n):` | A `def` line needs a **colon** (SyntaxError). |
| 2 | `    print(n * n)` | `    return n * n` | `print` only **shows** the value and the function returns `None`, so `None + 1` raises TypeError. Use `return`. |
:::fixed
```python
def square(n):
    return n * n

print(square(4) + 1)
```
:::end

:::problem basic | Call before define | 1 error
**Task:** Print `Hello, Ada`.

```python bug
print(greet("Ada"))
def greet(name):
    return "Hello, " + name
```

Expected output (after fixing):

```text
Hello, Ada
```
:::hint
There is **1** error. Check line 1–3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'greet' is not defined (line 1)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1–3 | `print(greet("Ada"))`<br>`def greet(name):`<br>`    return "Hello, " + name` | `def greet(name):`<br>`    return "Hello, " + name`<br><br>`print(greet("Ada"))` | Python runs top to bottom: the function must be **defined before it's called** (NameError: name 'greet' is not defined). Move the call below the `def`. |
:::fixed
```python
def greet(name):
    return "Hello, " + name

print(greet("Ada"))
```
:::end

:::problem basic | Missing argument | 1 error
**Task:** Print the area of a 3 × 5 rectangle: 15.

```python bug
def area(w, h):
    return w * h

print(area(3))
```

Expected output (after fixing):

```text
15
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: area() missing 1 required positional argument: 'h' (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `print(area(3))` | `print(area(3, 5))` | `area` needs **two** arguments (TypeError: missing 1 required positional argument: 'h'). |
:::fixed
```python
def area(w, h):
    return w * h

print(area(3, 5))
```
:::end

:::problem basic | Return early | 1 error
**Task:** `is_even(7)` should print `False`.

```python bug
def is_even(n):
    if n % 2 == 0:
        return True

print(is_even(7))
```

Expected output (after fixing):

```text
False
```
:::hint
There is **1** error. Check line missing (line 4).
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
None
```

instead of

```text
False
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| missing (line 4) | *(nothing)* | `    return False` | With no `return` at the end, an odd number falls off the end of the function and it returns **`None`**, not `False`. |
:::fixed
```python
def is_even(n):
    if n % 2 == 0:
        return True
    return False

print(is_even(7))
```
:::end

:::problem basic | Default arguments | 1 error
**Task:** `power(3)` should give 9 (exponent 2 by default), and `power(2, 3)` 8.

```python bug
def power(exp=2, base):
    return base ** exp

print(power(3), power(2, 3))
```

Expected output (after fixing):

```text
9 8
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: parameter without a default follows parameter with a default (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `def power(exp=2, base):` | `def power(base, exp=2):` | A parameter **with** a default can't come before one **without** a default (SyntaxError). |
:::fixed
```python
def power(base, exp=2):
    return base ** exp

print(power(3), power(2, 3))
```
:::end

:::problem medium | Global counter | 1 error
**Task:** Each call to `tick()` increases the global counter. Print 2.

```python bug
count = 0

def tick():
    count += 1

tick()
tick()
print(count)
```

Expected output (after fixing):

```text
2
```
:::hint
There is **1** error. Check line missing (line 4).
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`UnboundLocalError: cannot access local variable 'count' where it is not associated with a value (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| missing (line 4) | *(nothing)* | `    global count` | Assigning to `count` inside the function makes it **local**, so `count += 1` reads it before it's set: **UnboundLocalError**. Declare `global count` (better: return the new value). |
:::fixed
```python
count = 0

def tick():
    global count
    count += 1

tick()
tick()
print(count)
```
:::end

:::problem medium | Return several values | 1 error
**Task:** Return the min and the max of `[4, 9, 1]` and print `1 9`.

```python bug
def min_max(nums):
    return min(nums)
    return max(nums)

lo, hi = min_max([4, 9, 1])
print(lo, hi)
```

Expected output (after fixing):

```text
1 9
```
:::hint
There is **1** error. Check line 2–3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: cannot unpack non-iterable int object (line 5)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2–3 | `    return min(nums)`<br>`    return max(nums)` | `    return min(nums), max(nums)` | A function stops at the **first `return`**: the second line never runs, so only one value comes back and unpacking into two names fails. Return a tuple. |
:::fixed
```python
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([4, 9, 1])
print(lo, hi)
```
:::end

:::problem medium | Local variable outside | 2 errors
**Task:** Compute a total inside a function and print it: 6.

```python bug
def add_all(nums):
    total = 0
    for n in nums:
        total += n

result = add_all([1, 2, 3])
print(total)
```

Expected output (after fixing):

```text
6
```
:::hint
There are **2** errors. Check lines missing (line 5), 7.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'total' is not defined (line 7)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| missing (line 5) | *(nothing)* | `    return total` | Without `return`, the function returns `None`. |
| 7 | `print(total)` | `print(result)` | `total` is **local** to the function and doesn't exist outside (NameError). Use the returned value. |
:::fixed
```python
def add_all(nums):
    total = 0
    for n in nums:
        total += n
    return total

result = add_all([1, 2, 3])
print(result)
```
:::end

:::problem medium | Mutable default argument | 2 errors
**Task:** Each call should start a fresh list: print `['a'] ['b']`.

```python bug
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("a"), add_item("b"))
```

Expected output (after fixing):

```text
['a'] ['b']
```
:::hint
There are **2** errors. Check lines 1, missing (lines 2–3).
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
['a', 'b'] ['a', 'b']
```

instead of

```text
['a'] ['b']
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `def add_item(item, items=[]):` | `def add_item(item, items=None):` | The default list is created **once** and shared by every call, so the second call returns `['a', 'b']`. Use `None` and create the list inside. |
| missing (lines 2–3) | *(nothing)* | `    if items is None:`<br>`        items = []` | Create a **new** list inside the function when none is passed. |
:::fixed
```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("a"), add_item("b"))
```
:::end

:::problem medium | Recursive factorial | 1 error
**Task:** Print `factorial(5)` = 120.

```python bug
def factorial(n):
    return n * factorial(n - 1)

print(factorial(5))
```

Expected output (after fixing):

```text
120
```
:::hint
There is **1** error. Check line missing (lines 2–3).
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`RecursionError: maximum recursion depth exceeded (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| missing (lines 2–3) | *(nothing)* | `    if n <= 1:`<br>`        return 1` | Without a **base case**, the recursion never stops: RecursionError (maximum recursion depth exceeded). |
:::fixed
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
```
:::end

:::problem medium | Keyword arguments | 1 error
**Task:** Call `describe` with keywords and print `Ada is 36`.

```python bug
def describe(name, age):
    return f"{name} is {age}"

print(describe(age=36, "Ada"))
```

Expected output (after fixing):

```text
Ada is 36
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: positional argument follows keyword argument (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `print(describe(age=36, "Ada"))` | `print(describe(age=36, name="Ada"))` | A **positional argument can't follow a keyword argument** (SyntaxError). Name both, or put the positional one first. |
:::fixed
```python
def describe(name, age):
    return f"{name} is {age}"

print(describe(age=36, name="Ada"))
```
:::end

:::problem hard | Lambda | 1 error
**Task:** Sort the words by length: `['go', 'java', 'python']`.

```python bug
words = ["python", "go", "java"]
print(sorted(words, key=lambda w: return len(w)))
```

Expected output (after fixing):

```text
['go', 'java', 'python']
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(sorted(words, key=lambda w: return len(w)))` | `print(sorted(words, key=lambda w: len(w)))` | A lambda is a **single expression**: no `return` keyword (SyntaxError). |
:::fixed
```python
words = ["python", "go", "java"]
print(sorted(words, key=lambda w: len(w)))
```
:::end

:::problem hard | Recursion that doesn't shrink | 1 error
**Task:** Sum 1 to n recursively: `sum_to(4)` = 10.

```python bug
def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n)

print(sum_to(4))
```

Expected output (after fixing):

```text
10
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`RecursionError: maximum recursion depth exceeded (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `    return n + sum_to(n)` | `    return n + sum_to(n - 1)` | The recursive call must work on a **smaller** problem (`n - 1`). `sum_to(n)` calls itself forever (RecursionError). |
:::fixed
```python
def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)

print(sum_to(4))
```
:::end

:::problem hard | Function as a value | 1 error
**Task:** Apply `double` to each number: `[2, 4, 6]`.

```python bug
def double(x):
    return x * 2

print(list(map(double(), [1, 2, 3])))
```

Expected output (after fixing):

```text
[2, 4, 6]
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: double() missing 1 required positional argument: 'x' (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `print(list(map(double(), [1, 2, 3])))` | `print(list(map(double, [1, 2, 3])))` | `double()` **calls** the function with no argument (TypeError). Pass the function itself: `map(double, ...)`. |
:::fixed
```python
def double(x):
    return x * 2

print(list(map(double, [1, 2, 3])))
```
:::end

:::problem hard | Validate inside a function | 2 errors
**Task:** `safe_div(10, 0)` should return `None`, `safe_div(10, 4)` 2.5. Print both.

```python bug
def safe_div(a, b):
    if b = 0:
        return None
    return a // b

print(safe_div(10, 0), safe_div(10, 4))
```

Expected output (after fixing):

```text
None 2.5
```
:::hint
There are **2** errors. Check lines 2, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='? (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `    if b = 0:` | `    if b == 0:` | `=` in a condition (SyntaxError): use `==`. |
| 4 | `    return a // b` | `    return a / b` | `//` floors: `10 // 4` is 2, not 2.5. Use `/`. |
:::fixed
```python
def safe_div(a, b):
    if b == 0:
        return None
    return a / b

print(safe_div(10, 0), safe_div(10, 4))
```
:::end
