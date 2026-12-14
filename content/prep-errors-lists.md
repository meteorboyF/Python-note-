# 🐞 Error finding · Lists & tuples

Errors in this topic: **index out of range**, `append` vs `extend`, methods that **return `None`** (`sort`, `append`, `reverse`), **aliasing** (`b = a` is not a copy), tuples are **immutable**, the one-element tuple `(5,)`, and `remove`/`pop` confusion.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Add an item | 1 error
**Task:** Add 4 to the list and print `[1, 2, 3, 4]`.

```python bug
nums = [1, 2, 3]
nums = nums.append(4)
print(nums)
```

Expected output (after fixing):

```text
[1, 2, 3, 4]
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
None
```

instead of

```text
[1, 2, 3, 4]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `nums = nums.append(4)` | `nums.append(4)` | `append` changes the list **in place and returns `None`**, so this sets `nums` to `None`. |
:::fixed
```python
nums = [1, 2, 3]
nums.append(4)
print(nums)
```
:::end

:::problem basic | Last element | 1 error
**Task:** Print the last element of `[10, 20, 30]`.

```python bug
nums = [10, 20, 30]
print(nums[len(nums)])
```

Expected output (after fixing):

```text
30
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndexError: list index out of range (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(nums[len(nums)])` | `print(nums[len(nums) - 1])` | Valid indexes are 0 to `len - 1`: `nums[3]` raises **IndexError**. Use `len(nums) - 1` or simply `-1`. |
:::fixed
```python
nums = [10, 20, 30]
print(nums[len(nums) - 1])
```
:::end

:::problem basic | Sort a list | 1 error
**Task:** Print `[1, 2, 5, 9]`.

```python bug
nums = [5, 2, 9, 1]
nums = nums.sort()
print(nums)
```

Expected output (after fixing):

```text
[1, 2, 5, 9]
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
None
```

instead of

```text
[1, 2, 5, 9]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `nums = nums.sort()` | `nums.sort()` | `sort()` sorts **in place and returns `None`**. Either call `nums.sort()` alone, or use `nums = sorted(nums)`. |
:::fixed
```python
nums = [5, 2, 9, 1]
nums.sort()
print(nums)
```
:::end

:::problem basic | Sum and average | 2 errors
**Task:** Print the sum (60) and the average (20.0) of `[10, 20, 30]`.

```python bug
marks = [10, 20, 30
total = sum(marks)
print(total, total / marks.len())
```

Expected output (after fixing):

```text
60 20.0
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: '[' was never closed (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `marks = [10, 20, 30` | `marks = [10, 20, 30]` | Missing closing square bracket (SyntaxError). |
| 3 | `print(total, total / marks.len())` | `print(total, total / len(marks))` | Lists have **no `.len()` method** (AttributeError). Use the built-in `len(marks)`. |
:::fixed
```python
marks = [10, 20, 30]
total = sum(marks)
print(total, total / len(marks))
```
:::end

:::problem basic | Tuple is immutable | 1 error
**Task:** Change the point (3, 4) to (5, 4) and print it.

```python bug
point = (3, 4)
point[0] = 5
print(point)
```

Expected output (after fixing):

```text
(5, 4)
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: 'tuple' object does not support item assignment (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `point[0] = 5` | `point = (5, point[1])` | Tuples are **immutable**: item assignment raises **TypeError**. Build a new tuple. |
:::fixed
```python
point = (3, 4)
point = (5, point[1])
print(point)
```
:::end

:::problem medium | Extend vs append | 1 error
**Task:** Join two lists into `[1, 2, 3, 4]`.

```python bug
a = [1, 2]
b = [3, 4]
a.append(b)
print(a)
```

Expected output (after fixing):

```text
[1, 2, 3, 4]
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
[1, 2, [3, 4]]
```

instead of

```text
[1, 2, 3, 4]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `a.append(b)` | `a.extend(b)` | `append` adds the **whole list as one item**: `[1, 2, [3, 4]]`. To add each item, use `extend` (or `a + b`). |
:::fixed
```python
a = [1, 2]
b = [3, 4]
a.extend(b)
print(a)
```
:::end

:::problem medium | Copy, not alias | 1 error
**Task:** Make a copy, change the copy, and keep the original: print `[1, 2] [1, 2, 3]`.

```python bug
original = [1, 2]
copy = original
copy.append(3)
print(original, copy)
```

Expected output (after fixing):

```text
[1, 2] [1, 2, 3]
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
[1, 2, 3] [1, 2, 3]
```

instead of

```text
[1, 2] [1, 2, 3]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `copy = original` | `copy = original.copy()` | `=` doesn't copy: both names point to the **same list**, so `original` changes too. Use `.copy()` or `original[:]`. |
:::fixed
```python
original = [1, 2]
copy = original.copy()
copy.append(3)
print(original, copy)
```
:::end

:::problem medium | Remove by value | 1 error
**Task:** Remove the value 20 from `[10, 20, 30]`.

```python bug
nums = [10, 20, 30]
nums.pop(20)
print(nums)
```

Expected output (after fixing):

```text
[10, 30]
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndexError: pop index out of range (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `nums.pop(20)` | `nums.remove(20)` | `pop(i)` removes by **index**, and index 20 doesn't exist (**IndexError**). `remove(x)` removes by value. |
:::fixed
```python
nums = [10, 20, 30]
nums.remove(20)
print(nums)
```
:::end

:::problem medium | Maximum by hand | 2 errors
**Task:** Find the largest of `[-7, -42, -3, -18]` without `max()`: -3.

```python bug
nums = [-7, -42, -3, -18]
biggest = 0
for n in nums:
    if n > biggest:
        n = biggest
print(biggest)
```

Expected output (after fixing):

```text
-3
```
:::hint
There are **2** errors. Check lines 2, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
0
```

instead of

```text
-3
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `biggest = 0` | `biggest = nums[0]` | Starting at 0 fails when every number is negative. Start with the **first element**. |
| 5 | `        n = biggest` | `        biggest = n` | The assignment is **backwards**: it overwrites the loop variable instead of updating `biggest`. |
:::fixed
```python
nums = [-7, -42, -3, -18]
biggest = nums[0]
for n in nums:
    if n > biggest:
        biggest = n
print(biggest)
```
:::end

:::problem medium | One-element tuple | 1 error
**Task:** Make a tuple containing just 5 and print its length, 1.

```python bug
t = (5)
print(len(t))
```

Expected output (after fixing):

```text
1
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: object of type 'int' has no len() (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `t = (5)` | `t = (5,)` | `(5)` is just the **number 5** in brackets. `len(5)` raises TypeError. A one-element tuple needs a **trailing comma**: `(5,)`. |
:::fixed
```python
t = (5,)
print(len(t))
```
:::end

:::problem medium | Unpacking a tuple | 1 error
**Task:** Unpack `("Ada", 36, "London")` and print `Ada 36`.

```python bug
person = ("Ada", 36, "London")
name, age = person
print(name, age)
```

Expected output (after fixing):

```text
Ada 36
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: too many values to unpack (expected 2) (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `name, age = person` | `name, age, city = person` | Three values can't unpack into two names (**ValueError: too many values to unpack**). |
:::fixed
```python
person = ("Ada", 36, "London")
name, age, city = person
print(name, age)
```
:::end

:::problem hard | Squares with a comprehension | 1 error
**Task:** Print the squares of 1 to 5: `[1, 4, 9, 16, 25]`.

```python bug
squares = [x ** 2 for x in range(5)]
print(squares)
```

Expected output (after fixing):

```text
[1, 4, 9, 16, 25]
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
[0, 1, 4, 9, 16]
```

instead of

```text
[1, 4, 9, 16, 25]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `squares = [x ** 2 for x in range(5)]` | `squares = [x ** 2 for x in range(1, 6)]` | `range(5)` is 0 to 4, giving `[0, 1, 4, 9, 16]`. Use `range(1, 6)`. |
:::fixed
```python
squares = [x ** 2 for x in range(1, 6)]
print(squares)
```
:::end

:::problem hard | Second largest | 1 error
**Task:** Print the second largest unique value of `[4, 9, 9, 2]`: 4.

```python bug
nums = [4, 9, 9, 2]
unique = sorted(nums)
print(unique[-2])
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
9
```

instead of

```text
4
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `unique = sorted(nums)` | `unique = sorted(set(nums))` | With the duplicate 9, `sorted(nums)[-2]` is 9 again. Remove duplicates first with `set`. |
:::fixed
```python
nums = [4, 9, 9, 2]
unique = sorted(set(nums))
print(unique[-2])
```
:::end

:::problem hard | List of lists | 1 error
**Task:** Make a 3 × 3 grid of zeros, set the centre to 1, and print it.

```python bug
grid = [[0] * 3] * 3
grid[1][1] = 1
print(grid)
```

Expected output (after fixing):

```text
[[0, 0, 0], [0, 1, 0], [0, 0, 0]]
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
[[0, 1, 0], [0, 1, 0], [0, 1, 0]]
```

instead of

```text
[[0, 0, 0], [0, 1, 0], [0, 0, 0]]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `grid = [[0] * 3] * 3` | `grid = [[0] * 3 for _ in range(3)]` | `* 3` repeats a reference to the **same inner list** three times, so setting one cell changes the whole column. Build each row separately with a comprehension. |
:::fixed
```python
grid = [[0] * 3 for _ in range(3)]
grid[1][1] = 1
print(grid)
```
:::end

:::problem hard | Reverse and print | 1 error
**Task:** Print `[3, 2, 1]` and then the original reversed in place.

```python bug
nums = [1, 2, 3]
nums = nums.reverse
print(nums)
```

Expected output (after fixing):

```text
[3, 2, 1]
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
<built-in method reverse of list object at 0x70bb68406240>
```

instead of

```text
[3, 2, 1]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `nums = nums.reverse` | `nums.reverse()` | Two errors: without `()` the method is never **called**, and `reverse()` returns `None` anyway. Just call `nums.reverse()`. |
:::fixed
```python
nums = [1, 2, 3]
nums.reverse()
print(nums)
```
:::end
