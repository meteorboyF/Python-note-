# 🐞 Error finding · Dictionaries

Errors in this topic: **KeyError** on missing keys (use `.get`), looping over a dict gives **keys** (`.items()` for pairs), unhashable (mutable) keys, changing a dict's size while looping, and aliasing instead of copying.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Look up a phone number | 2 errors
**Task:** Print Ada's number.

```python bug
phones = {"Ada": "0171", "Linus" "0181"}
print(phones[Ada])
```

Expected output (after fixing):

```text
0171
```
:::hint
There are **2** errors. Check lines 1, 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: ':' expected after dictionary key (line 1)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 1 | `phones = {"Ada": "0171", "Linus" "0181"}` | `phones = {"Ada": "0171", "Linus": "0181"}` | Each pair needs a **colon** between key and value (SyntaxError). |
| 2 | `print(phones[Ada])` | `print(phones["Ada"])` | `Ada` without quotes is a variable name (NameError). The key is the string `"Ada"`. |
:::fixed
```python
phones = {"Ada": "0171", "Linus": "0181"}
print(phones["Ada"])
```
:::end

:::problem basic | Missing key | 1 error
**Task:** Print the stock of grapes, or 0 if there are none.

```python bug
stock = {"apple": 10, "banana": 6}
print(stock["grape"])
```

Expected output (after fixing):

```text
0
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`KeyError: 'grape' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(stock["grape"])` | `print(stock.get("grape", 0))` | `d[key]` raises **KeyError** for a missing key. `get(key, default)` returns the default instead. |
:::fixed
```python
stock = {"apple": 10, "banana": 6}
print(stock.get("grape", 0))
```
:::end

:::problem basic | Add and update | 1 error
**Task:** Add `mango: 5`, then add 2 more apples. Print the dict.

```python bug
stock = {"apple": 10}
stock.add("mango", 5)
stock["apple"] += 2
print(stock)
```

Expected output (after fixing):

```text
{'apple': 12, 'mango': 5}
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'dict' object has no attribute 'add' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `stock.add("mango", 5)` | `stock["mango"] = 5` | Dicts have **no `add` method** (AttributeError). Assign with `stock["mango"] = 5`. |
:::fixed
```python
stock = {"apple": 10}
stock["mango"] = 5
stock["apple"] += 2
print(stock)
```
:::end

:::problem basic | Loop over pairs | 1 error
**Task:** Print every `name score` pair.

```python bug
scores = {"Ada": 90, "Bob": 75}
for name, score in scores:
    print(name, score)
```

Expected output (after fixing):

```text
Ada 90
Bob 75
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`ValueError: too many values to unpack (expected 2) (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `for name, score in scores:` | `for name, score in scores.items():` | Looping over a dict gives only the **keys**, and a key string can't unpack into two names (ValueError). Use `.items()`. |
:::fixed
```python
scores = {"Ada": 90, "Bob": 75}
for name, score in scores.items():
    print(name, score)
```
:::end

:::problem basic | Count words | 1 error
**Task:** Count each word in `a b a`: `{'a': 2, 'b': 1}`.

```python bug
counts = {}
for w in "a b a".split():
    counts[w] += 1
print(counts)
```

Expected output (after fixing):

```text
{'a': 2, 'b': 1}
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`KeyError: 'a' (line 3)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `    counts[w] += 1` | `    counts[w] = counts.get(w, 0) + 1` | The first time a word appears it isn't a key yet (**KeyError**). Use `counts.get(w, 0) + 1`. |
:::fixed
```python
counts = {}
for w in "a b a".split():
    counts[w] = counts.get(w, 0) + 1
print(counts)
```
:::end

:::problem basic | Delete a key | 1 error
**Task:** Remove `"pen"` from the stock and print `{'ink': 2}`.

```python bug
stock = {"pen": 5, "ink": 2}
stock.remove("pen")
print(stock)
```

Expected output (after fixing):

```text
{'ink': 2}
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'dict' object has no attribute 'remove' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `stock.remove("pen")` | `del stock["pen"]` | Dicts have **no `remove` method** (AttributeError). Use `del stock["pen"]` or `stock.pop("pen")`. |
:::fixed
```python
stock = {"pen": 5, "ink": 2}
del stock["pen"]
print(stock)
```
:::end

:::problem basic | Values and keys | 1 error
**Task:** Print the total of all the prices: 75.

```python bug
prices = {"tea": 20, "cake": 55}
print(sum(prices))
```

Expected output (after fixing):

```text
75
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +: 'int' and 'str' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(sum(prices))` | `print(sum(prices.values()))` | Summing a dict sums its **keys** (strings): TypeError. Sum `prices.values()`. |
:::fixed
```python
prices = {"tea": 20, "cake": 55}
print(sum(prices.values()))
```
:::end

:::problem medium | List as a key | 2 errors
**Task:** Store a distance for the point (0, 0) and print it.

```python bug
dist = {}
dist[[0, 0]] = 0
print(dist[[0, 0]])
```

Expected output (after fixing):

```text
0
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unhashable type: 'list' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `dist[[0, 0]] = 0` | `dist[(0, 0)] = 0` | A **list is mutable, so it's unhashable** and can't be a dict key (TypeError). Use a tuple. |
| 3 | `print(dist[[0, 0]])` | `print(dist[(0, 0)])` | Same problem when reading it. |
:::fixed
```python
dist = {}
dist[(0, 0)] = 0
print(dist[(0, 0)])
```
:::end

:::problem medium | Sort by value | 1 error
**Task:** Print the subjects sorted by mark, highest first: `[('Physics', 92), ('Math', 78)]`.

```python bug
marks = {"Math": 78, "Physics": 92}
ranked = sorted(marks, key=lambda kv: kv[1], reverse=True)
print(ranked)
```

Expected output (after fixing):

```text
[('Physics', 92), ('Math', 78)]
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
['Physics', 'Math']
```

instead of

```text
[('Physics', 92), ('Math', 78)]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `ranked = sorted(marks, key=lambda kv: kv[1], reverse=True)` | `ranked = sorted(marks.items(), key=lambda kv: kv[1], reverse=True)` | Sorting the dict sorts its **keys** (strings), and `kv[1]` becomes the 2nd *letter*. Sort `marks.items()` to get (key, value) pairs. |
:::fixed
```python
marks = {"Math": 78, "Physics": 92}
ranked = sorted(marks.items(), key=lambda kv: kv[1], reverse=True)
print(ranked)
```
:::end

:::problem medium | Check a key exists | 1 error
**Task:** Print `found` if `"cake"` is a key.

```python bug
prices = {"tea": 20, "cake": 55}
if prices.has_key("cake"):
    print("found")
```

Expected output (after fixing):

```text
found
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'dict' object has no attribute 'has_key' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if prices.has_key("cake"):` | `if "cake" in prices:` | `has_key` was removed in Python 3 (AttributeError). Use the `in` operator. |
:::fixed
```python
prices = {"tea": 20, "cake": 55}
if "cake" in prices:
    print("found")
```
:::end

:::problem hard | Delete while looping | 1 error
**Task:** Remove every item with a quantity of 0: print `{'pen': 3}`.

```python bug
stock = {"pen": 3, "ink": 0, "cap": 0}
for k in stock:
    if stock[k] == 0:
        del stock[k]
print(stock)
```

Expected output (after fixing):

```text
{'pen': 3}
```
:::hint
There is **1** error. Check line 2–4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`RuntimeError: dictionary changed size during iteration (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2–4 | `for k in stock:`<br>`    if stock[k] == 0:`<br>`        del stock[k]` | `stock = {k: v for k, v in stock.items() if v > 0}` | Deleting keys while looping over the same dict raises **RuntimeError: dictionary changed size during iteration**. Build a new dict (or loop over `list(stock)`). |
:::fixed
```python
stock = {"pen": 3, "ink": 0, "cap": 0}
stock = {k: v for k, v in stock.items() if v > 0}
print(stock)
```
:::end

:::problem hard | Merge, summing counts | 2 errors
**Task:** Merge two inventories, adding the quantities: `{'a': 3, 'b': 5, 'c': 1}`.

```python bug
s1 = {"a": 1, "b": 2}
s2 = {"a": 2, "b": 3, "c": 1}
merged = s1
for k, v in s2.items():
    merged[k] = v
print(merged)
```

Expected output (after fixing):

```text
{'a': 3, 'b': 5, 'c': 1}
```
:::hint
There are **2** errors. Check lines 3, 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
{'a': 2, 'b': 3, 'c': 1}
```

instead of

```text
{'a': 3, 'b': 5, 'c': 1}
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `merged = s1` | `merged = dict(s1)` | That's an **alias**, not a copy: `s1` would be changed too. Use `dict(s1)` or `s1.copy()`. |
| 5 | `    merged[k] = v` | `    merged[k] = merged.get(k, 0) + v` | This **replaces** the quantity instead of adding to it. |
:::fixed
```python
s1 = {"a": 1, "b": 2}
s2 = {"a": 2, "b": 3, "c": 1}
merged = dict(s1)
for k, v in s2.items():
    merged[k] = merged.get(k, 0) + v
print(merged)
```
:::end

:::problem hard | Invert a dictionary | 1 error
**Task:** Swap keys and values: `{'Dhaka': 'BD', 'Tokyo': 'JP'}`.

```python bug
capitals = {"BD": "Dhaka", "JP": "Tokyo"}
inverted = {v: k for k, v in capitals}
print(inverted)
```

Expected output (after fixing):

```text
{'Dhaka': 'BD', 'Tokyo': 'JP'}
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
{'D': 'B', 'P': 'J'}
```

instead of

```text
{'Dhaka': 'BD', 'Tokyo': 'JP'}
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `inverted = {v: k for k, v in capitals}` | `inverted = {v: k for k, v in capitals.items()}` | Iterating a dict gives keys only, and a 2-letter key like `"BD"` gets unpacked into `k = 'B'`, `v = 'D'`. Use `.items()`. |
:::fixed
```python
capitals = {"BD": "Dhaka", "JP": "Tokyo"}
inverted = {v: k for k, v in capitals.items()}
print(inverted)
```
:::end

:::problem hard | Nested dictionary average | 1 error
**Task:** Print each student's average: `{'Amina': 85.0, 'Tariq': 80.0}`.

```python bug
students = {"Amina": {"math": 90, "eng": 80}, "Tariq": {"math": 75, "eng": 85}}
avg = {}
for name, subj in students.items():
    avg[name] = sum(subj) / len(subj)
print(avg)
```

Expected output (after fixing):

```text
{'Amina': 85.0, 'Tariq': 80.0}
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +: 'int' and 'str' (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `    avg[name] = sum(subj) / len(subj)` | `    avg[name] = sum(subj.values()) / len(subj)` | `sum(subj)` tries to add the **keys** (strings): TypeError. Sum `subj.values()`. |
:::fixed
```python
students = {"Amina": {"math": 90, "eng": 80}, "Tariq": {"math": 75, "eng": 85}}
avg = {}
for name, subj in students.items():
    avg[name] = sum(subj.values()) / len(subj)
print(avg)
```
:::end

:::problem hard | Nested dictionary | 1 error
**Task:** Print Ada's maths mark: 90.

```python bug
students = {"Ada": {"math": 90, "eng": 80}}
print(students["math"]["Ada"])
```

Expected output (after fixing):

```text
90
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`KeyError: 'math' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(students["math"]["Ada"])` | `print(students["Ada"]["math"])` | The keys are used in the **wrong order**: the outer dict is keyed by student, so `students["math"]` raises KeyError. Go outer → inner: `["Ada"]["math"]`. |
:::fixed
```python
students = {"Ada": {"math": 90, "eng": 80}}
print(students["Ada"]["math"])
```
:::end
