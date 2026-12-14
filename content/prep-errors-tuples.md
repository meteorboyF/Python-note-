# 🐞 Error finding · Tuples

Errors in this topic: tuples are **immutable** (no item assignment, no `append`), the one-element tuple `(5,)`, **unpacking** with the wrong number of names, tuples of tuples, sorting tuples with `key=`, and converting between tuples and lists.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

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

:::problem basic | No append on tuples | 1 error
**Task:** Add 4 to the end of `(1, 2, 3)` and print `(1, 2, 3, 4)`.

```python bug
t = (1, 2, 3)
t.append(4)
print(t)
```

Expected output (after fixing):

```text
(1, 2, 3, 4)
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'tuple' object has no attribute 'append' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `t.append(4)` | `t = t + (4,)` | Tuples are immutable and have **no `append`** (AttributeError). Build a new tuple with `+ (4,)`. |
:::fixed
```python
t = (1, 2, 3)
t = t + (4,)
print(t)
```
:::end

:::problem basic | Return two values | 2 errors
**Task:** A function returns the min and max. Print `1 9`.

```python bug
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max[4, 9, 1]
print(lo hi)
```

Expected output (after fixing):

```text
1 9
```
:::hint
There are **2** errors. Check lines 4, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: invalid syntax. Perhaps you forgot a comma? (line 5)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `lo, hi = min_max[4, 9, 1]` | `lo, hi = min_max([4, 9, 1])` | A function is **called** with round brackets: `min_max([4, 9, 1])`. Square brackets try to index the function (TypeError). |
| 5 | `print(lo hi)` | `print(lo, hi)` | Missing comma between the print arguments (SyntaxError). |
:::fixed
```python
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([4, 9, 1])
print(lo, hi)
```
:::end

:::problem basic | Count in a tuple | 1 error
**Task:** Print how many times 7 appears in `(7, 2, 7, 7)`: 3.

```python bug
t = (7, 2, 7, 7)
print(t.count())
```

Expected output (after fixing):

```text
3
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: tuple.count() takes exactly one argument (0 given) (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(t.count())` | `print(t.count(7))` | `count` needs the value to count as an argument (TypeError: count() takes exactly one argument). |
:::fixed
```python
t = (7, 2, 7, 7)
print(t.count(7))
```
:::end

:::problem basic | Tuple to list and back | 2 errors
**Task:** Change the second item of `("a", "b", "c")` to `"x"`, and print the tuple `('a', 'x', 'c')`.

```python bug
t = ("a", "b", "c")
temp = list(t)
temp[2] = "x"
t = temp
print(t)
```

Expected output (after fixing):

```text
('a', 'x', 'c')
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
['a', 'b', 'x']
```

instead of

```text
('a', 'x', 'c')
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `temp[2] = "x"` | `temp[1] = "x"` | Indexes start at 0, so the **second** item is index 1. |
| 4 | `t = temp` | `t = tuple(temp)` | `t` would now be a **list** `['a', 'x', 'c']`. Convert back with `tuple(temp)`. |
:::fixed
```python
t = ("a", "b", "c")
temp = list(t)
temp[1] = "x"
t = tuple(temp)
print(t)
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

:::problem medium | Swap with a tuple | 1 error
**Task:** Swap `a` and `b` and print `a = 2 b = 1`.

```python bug
a, b = 1, 2
a = b, a
print("a =", a, "b =", b)
```

Expected output (after fixing):

```text
a = 2 b = 1
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
a = (2, 1) b = 2
```

instead of

```text
a = 2 b = 1
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `a = b, a` | `a, b = b, a` | This makes `a` the **tuple** `(2, 1)` and leaves `b` unchanged. Both names go on the left: `a, b = b, a`. |
:::fixed
```python
a, b = 1, 2
a, b = b, a
print("a =", a, "b =", b)
```
:::end

:::problem medium | Loop over pairs | 2 errors
**Task:** Print each student and mark: `Ada 90`, `Bob 75`.

```python bug
records = [("Ada", 90), ("Bob", 75)]
for name, mark in records
    print(records[0], records[1])
```

Expected output (after fixing):

```text
Ada 90
Bob 75
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 2)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `for name, mark in records` | `for name, mark in records:` | Missing colon (SyntaxError). |
| 3 | `    print(records[0], records[1])` | `    print(name, mark)` | This prints the **same two tuples** every time. Use the unpacked loop variables. |
:::fixed
```python
records = [("Ada", 90), ("Bob", 75)]
for name, mark in records:
    print(name, mark)
```
:::end

:::problem medium | Sort tuples by the second item | 1 error
**Task:** Sort `(product, price)` pairs by price, cheapest first: `[('pen', 10), ('ink', 25), ('bag', 50)]`.

```python bug
items = [("bag", 50), ("pen", 10), ("ink", 25)]
items.sort(key=lambda t: t[2])
print(items)
```

Expected output (after fixing):

```text
[('pen', 10), ('ink', 25), ('bag', 50)]
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndexError: tuple index out of range (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `items.sort(key=lambda t: t[2])` | `items.sort(key=lambda t: t[1])` | Each tuple has indexes 0 and 1. `t[2]` raises **IndexError**: the price is `t[1]`. |
:::fixed
```python
items = [("bag", 50), ("pen", 10), ("ink", 25)]
items.sort(key=lambda t: t[1])
print(items)
```
:::end

:::problem medium | Tuple in a dictionary key | 2 errors
**Task:** Store the distance between cities as `dist[("A", "B")] = 5` and print it.

```python bug
dist = {}
dist[["A", "B"]] = 5
print(dist[("B", "A")])
```

Expected output (after fixing):

```text
5
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unhashable type: 'list' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `dist[["A", "B"]] = 5` | `dist[("A", "B")] = 5` | A list is mutable, so it's **unhashable** and can't be a key (TypeError). A tuple can: `("A", "B")`. |
| 3 | `print(dist[("B", "A")])` | `print(dist[("A", "B")])` | `("B", "A")` is a **different** tuple from `("A", "B")`: order matters (KeyError). |
:::fixed
```python
dist = {}
dist[("A", "B")] = 5
print(dist[("A", "B")])
```
:::end

:::problem hard | Max by second value | 2 errors
**Task:** Print the name with the highest mark: `Cy`.

```python bug
marks = [("Zed", 81), ("Bob", 75), ("Cy", 92)]
best = max(marks)
print(best[1])
```

Expected output (after fixing):

```text
Cy
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
81
```

instead of

```text
Cy
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `best = max(marks)` | `best = max(marks, key=lambda t: t[1])` | Without `key`, tuples are compared by their **first** item (the name), so `Zed` wins because it comes last alphabetically. Add `key=lambda t: t[1]` to compare the marks. |
| 3 | `print(best[1])` | `print(best[0])` | `best[1]` is the **mark** (92). The name is `best[0]`. |
:::fixed
```python
marks = [("Zed", 81), ("Bob", 75), ("Cy", 92)]
best = max(marks, key=lambda t: t[1])
print(best[0])
```
:::end

:::problem hard | Nested tuple access | 1 error
**Task:** From `point = ((1, 2), (3, 4))` print the y of the second point: 4.

```python bug
point = ((1, 2), (3, 4))
print(point[2][1])
```

Expected output (after fixing):

```text
4
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndexError: tuple index out of range (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(point[2][1])` | `print(point[1][1])` | There are only two inner tuples (indexes 0 and 1), so `point[2]` raises **IndexError**. |
:::fixed
```python
point = ((1, 2), (3, 4))
print(point[1][1])
```
:::end

:::problem hard | zip into tuples | 1 error
**Task:** Pair names with ages and print `[('Ada', 36), ('Bob', 41)]`.

```python bug
names = ["Ada", "Bob"]
ages = [36, 41]
pairs = zip(names, ages)
print(pairs)
```

Expected output (after fixing):

```text
[('Ada', 36), ('Bob', 41)]
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
<zip object at 0x7a4caffa7200>
```

instead of

```text
[('Ada', 36), ('Bob', 41)]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `pairs = zip(names, ages)` | `pairs = list(zip(names, ages))` | `zip` returns a lazy **zip object**, so printing it shows `<zip object at …>`. Wrap it in `list(...)`. |
:::fixed
```python
names = ["Ada", "Bob"]
ages = [36, 41]
pairs = list(zip(names, ages))
print(pairs)
```
:::end

:::problem hard | Tuple comparison | 2 errors
**Task:** Check whether version (3, 10) is newer than (3, 9): print `True`.

```python bug
new = ("3", "10")
old = ("3", "9")
print(new > old)
```

Expected output (after fixing):

```text
True
```
:::hint
There are **2** errors. Check lines 1, 2.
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
| 1 | `new = ("3", "10")` | `new = (3, 10)` | With **strings**, `"10" < "9"` (text compares character by character: `"1" < "9"`), so the answer becomes False. Version parts must be numbers. |
| 2 | `old = ("3", "9")` | `old = (3, 9)` | Same: use the numbers 3 and 9. |
:::fixed
```python
new = (3, 10)
old = (3, 9)
print(new > old)
```
:::end
