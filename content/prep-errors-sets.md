# 🐞 Error finding · Sets

Errors in this topic: `{}` is an empty **dict** (use `set()`), sets are **unordered** (no indexing or slicing), `add` vs `update`, `remove` vs `discard`, set operators (`&`, `|`, `-`, `^`), and mutable items (lists) inside a set.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Add vs append | 1 error
**Task:** Add 4 to the set and print `{1, 2, 3, 4}`.

```python bug
s = {1, 2, 3}
s.append(4)
print(s)
```

Expected output (after fixing):

```text
{1, 2, 3, 4}
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'set' object has no attribute 'append' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `s.append(4)` | `s.add(4)` | Sets have **no `append`** (AttributeError): they're unordered, so there's no "end". Use `add`. |
:::fixed
```python
s = {1, 2, 3}
s.add(4)
print(s)
```
:::end

:::problem basic | Duplicates disappear | 1 error
**Task:** Print the number of different colours: 3.

```python bug
colours = ["red", "blue", "red", "green", "blue"]
unique = {colours}
print(len(unique))
```

Expected output (after fixing):

```text
3
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unhashable type: 'list' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `unique = {colours}` | `unique = set(colours)` | `{colours}` tries to put the **list itself** inside a set, and lists are unhashable (TypeError). Convert with `set(colours)`. |
:::fixed
```python
colours = ["red", "blue", "red", "green", "blue"]
unique = set(colours)
print(len(unique))
```
:::end

:::problem basic | Membership | 1 error
**Task:** Print `allowed` because `"ada"` is in the set of users.

```python bug
users = {"ada", "bob"}
if users.contains("ada"):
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

Python stops with **`AttributeError: 'set' object has no attribute 'contains' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if users.contains("ada"):` | `if "ada" in users:` | Sets have no `contains` method (AttributeError). Use `in` (which is O(1) for sets). |
:::fixed
```python
users = {"ada", "bob"}
if "ada" in users:
    print("allowed")
```
:::end

:::problem medium | Empty set | 1 error
**Task:** Create an empty set, add 3, and print `{3}`.

```python bug
s = {}
s.add(3)
print(s)
```

Expected output (after fixing):

```text
{3}
```
:::hint
There is **1** error. Check line 1.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'dict' object has no attribute 'add' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `s = {}` | `s = set()` | `{}` is an empty **dict**, not a set, and dicts have no `.add` (AttributeError). Use `set()`. |
:::fixed
```python
s = set()
s.add(3)
print(s)
```
:::end

:::problem medium | Unique values | 1 error
**Task:** Print the number of distinct values in `[1, 2, 2, 3, 3, 3]`: 3.

```python bug
nums = [1, 2, 2, 3, 3, 3]
print(len(nums))
```

Expected output (after fixing):

```text
3
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
6
```

instead of

```text
3
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(len(nums))` | `print(len(set(nums)))` | `len(nums)` counts every item (6). Convert to a `set` to drop duplicates. |
:::fixed
```python
nums = [1, 2, 2, 3, 3, 3]
print(len(set(nums)))
```
:::end

:::problem medium | Set has no index | 1 error
**Task:** Print the smallest element of `{5, 1, 9}`.

```python bug
s = {5, 1, 9}
print(s[0])
```

Expected output (after fixing):

```text
1
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: 'set' object is not subscriptable (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(s[0])` | `print(min(s))` | Sets are **unordered**, so they can't be indexed (TypeError: 'set' object is not subscriptable). Use `min(s)`. |
:::fixed
```python
s = {5, 1, 9}
print(min(s))
```
:::end

:::problem medium | remove vs discard | 1 error
**Task:** Remove `"cy"` if present (it isn't), then print the set's size: 2.

```python bug
users = {"ada", "bob"}
users.remove("cy")
print(len(users))
```

Expected output (after fixing):

```text
2
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`KeyError: 'cy' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `users.remove("cy")` | `users.discard("cy")` | `remove` raises **KeyError** when the item is missing. `discard` removes it only if present, with no error. |
:::fixed
```python
users = {"ada", "bob"}
users.discard("cy")
print(len(users))
```
:::end

:::problem medium | Union | 1 error
**Task:** Combine two clubs and print the sorted members: `['ada', 'bob', 'cy']`.

```python bug
chess = {"ada", "bob"}
music = {"bob", "cy"}
print(sorted(chess + music))
```

Expected output (after fixing):

```text
['ada', 'bob', 'cy']
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +: 'set' and 'set' (line 3)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(sorted(chess + music))` | `print(sorted(chess \| music))` | Sets don't support `+` (TypeError). Union is `\|` (or `.union()`). |
:::fixed
```python
chess = {"ada", "bob"}
music = {"bob", "cy"}
print(sorted(chess | music))
```
:::end

:::problem medium | Difference | 1 error
**Task:** Print the students who do chess but not music: `{'ada'}`.

```python bug
chess = {"ada", "bob"}
music = {"bob", "cy"}
print(music - chess)
```

Expected output (after fixing):

```text
{'ada'}
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
{'cy'}
```

instead of

```text
{'ada'}
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(music - chess)` | `print(chess - music)` | Difference is **not symmetric**: `music - chess` gives `{'cy'}`, the ones in music but not chess. |
:::fixed
```python
chess = {"ada", "bob"}
music = {"bob", "cy"}
print(chess - music)
```
:::end

:::problem medium | Add several items | 1 error
**Task:** Add 4 and 5 to the set and print its size: 5.

```python bug
s = {1, 2, 3}
s.add([4, 5])
print(len(s))
```

Expected output (after fixing):

```text
5
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unhashable type: 'list' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `s.add([4, 5])` | `s.update([4, 5])` | `add` takes **one** item, and a list is unhashable (TypeError). `update` adds every item of an iterable. |
:::fixed
```python
s = {1, 2, 3}
s.update([4, 5])
print(len(s))
```
:::end

:::problem hard | Set operations | 2 errors
**Task:** Print the students in both clubs (`{'Ada'}`) and in either club (sorted): `['Ada', 'Bob', 'Cy']`.

```python bug
chess = {"Ada", "Bob"}
music = {"Ada", "Cy"}
print(chess and music)
print(sorted(chess + music))
```

Expected output (after fixing):

```text
{'Ada'}
['Ada', 'Bob', 'Cy']
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +: 'set' and 'set' (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(chess and music)` | `print(chess & music)` | `and` is the **logical** operator: it returns `music` itself. Intersection is `&`. |
| 4 | `print(sorted(chess + music))` | `print(sorted(chess \| music))` | Sets don't support `+` (TypeError). Union is `\|`. |
:::fixed
```python
chess = {"Ada", "Bob"}
music = {"Ada", "Cy"}
print(chess & music)
print(sorted(chess | music))
```
:::end

:::problem hard | Sorted output | 1 error
**Task:** Print the unique letters of `banana` in alphabetical order: `['a', 'b', 'n']`.

```python bug
letters = set("banana")
print(letters.sort())
```

Expected output (after fixing):

```text
['a', 'b', 'n']
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'set' object has no attribute 'sort' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(letters.sort())` | `print(sorted(letters))` | Sets are unordered and have **no `sort` method** (AttributeError). `sorted(letters)` returns a sorted **list**. |
:::fixed
```python
letters = set("banana")
print(sorted(letters))
```
:::end

:::problem hard | Symmetric difference | 1 error
**Task:** Print the numbers in exactly one of the two sets: `[1, 4]`.

```python bug
a = {1, 2, 3}
b = {2, 3, 4}
print(sorted(a & b))
```

Expected output (after fixing):

```text
[1, 4]
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
[2, 3]
```

instead of

```text
[1, 4]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(sorted(a & b))` | `print(sorted(a ^ b))` | `&` is the **intersection** (in both: `[2, 3]`). In exactly one is the symmetric difference `^`. |
:::fixed
```python
a = {1, 2, 3}
b = {2, 3, 4}
print(sorted(a ^ b))
```
:::end

:::problem hard | First element of a set | 1 error
**Task:** Print the smallest of `{8, 3, 5}`: 3.

```python bug
s = {8, 3, 5}
print(s[0])
```

Expected output (after fixing):

```text
3
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: 'set' object is not subscriptable (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(s[0])` | `print(min(s))` | Sets can't be indexed: there's no "first" element (TypeError: 'set' object is not subscriptable). Use `min(s)`. |
:::fixed
```python
s = {8, 3, 5}
print(min(s))
```
:::end

:::problem hard | Sets in a loop | 2 errors
**Task:** Collect the distinct word lengths of `"a bb cc ddd"` and print them sorted: `[1, 2, 3]`.

```python bug
lengths = {}
for w in "a bb cc ddd".split():
    lengths.add(len)
print(sorted(lengths))
```

Expected output (after fixing):

```text
[1, 2, 3]
```
:::hint
There are **2** errors. Check lines 1, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'dict' object has no attribute 'add' (line 3)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `lengths = {}` | `lengths = set()` | `{}` is an empty **dict**, which has no `.add` (AttributeError). An empty set is `set()`. |
| 3 | `    lengths.add(len)` | `    lengths.add(len(w))` | This adds the **function** `len` itself, not the word's length. Call it: `len(w)`. |
:::fixed
```python
lengths = set()
for w in "a bb cc ddd".split():
    lengths.add(len(w))
print(sorted(lengths))
```
:::end
