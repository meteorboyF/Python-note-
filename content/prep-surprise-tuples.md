# 🎁 Surprise · Tuples

Programs with tuples: packing and unpacking, returning several values, sorting records, and building new tuples (because tuples can't change).

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Min, max and average | Exam practice
Write `stats(t)` returning `(min, max, average)` for a tuple of numbers.
:::starter
```python norun
def stats(t):
    # write your code here
    pass

print(stats((78.5, 89.0, 92.5, 64.0, 81.0)))   # (64.0, 92.5, 81.0)
```
:::tests
```python norun
assert stats((78.5, 89.0, 92.5, 64.0, 81.0)) == (64.0, 92.5, 81.0)
assert stats((5,)) == (5, 5, 5.0)
```
:::solution
```python
def stats(t):
    return min(t), max(t), sum(t) / len(t)

print(stats((78.5, 89.0, 92.5, 64.0, 81.0)))   # (64.0, 92.5, 81.0)
```
:::explain
`return a, b, c` returns one tuple. Note `(5,)`: a one-item tuple needs the comma.
:::end

:::program basic | Unpack a record | Exam practice
Write `describe(student)` for a `(name, age, dept)` tuple, returning e.g. `"Rahim (21) from CS"`.
:::starter
```python norun
def describe(student):
    # write your code here
    pass

print(describe(("Rahim", 21, "CS")))   # Rahim (21) from CS
```
:::tests
```python norun
assert describe(("Rahim", 21, "CS")) == "Rahim (21) from CS"
assert describe(("Ana", 19, "EEE")) == "Ana (19) from EEE"
```
:::solution
```python
def describe(student):
    name, age, dept = student
    return f"{name} ({age}) from {dept}"

print(describe(("Rahim", 21, "CS")))   # Rahim (21) from CS
```
:::explain
Unpacking gives each field a readable name instead of `student[0]`, `student[1]`, …
:::end

:::program basic | Replace in a tuple | Exam practice
Write `replace(t, old, new)` returning a **new** tuple with every `old` replaced by `new`.
:::starter
```python norun
def replace(t, old, new):
    # write your code here
    pass

print(replace(("red", "green", "blue"), "green", "emerald"))   # ('red', 'emerald', 'blue')
```
:::tests
```python norun
t = ("red", "green", "blue")
assert replace(t, "green", "emerald") == ("red", "emerald", "blue")
assert t == ("red", "green", "blue")
assert replace((1, 1, 2), 1, 0) == (0, 0, 2)
```
:::solution
```python
def replace(t, old, new):
    return tuple(new if x == old else x for x in t)

print(replace(("red", "green", "blue"), "green", "emerald"))   # ('red', 'emerald', 'blue')
```
:::explain
Tuples can't be changed (`t[1] = x` raises TypeError), so build a new one with `tuple(...)` around a generator.
:::end

:::program basic | Count and first position | Exam practice
Write `find(t, x)` returning `(count of x, index of the first x or -1)`.
:::starter
```python norun
def find(t, x):
    # write your code here
    pass

print(find((4, 7, 2, 7, 9, 7), 7))   # (3, 1)
```
:::tests
```python norun
assert find((4, 7, 2, 7, 9, 7), 7) == (3, 1)
assert find((1, 2), 5) == (0, -1)
```
:::solution
```python
def find(t, x):
    c = t.count(x)
    return c, (t.index(x) if c else -1)

print(find((4, 7, 2, 7, 9, 7), 7))   # (3, 1)
```
:::explain
Tuples have exactly two methods, `count` and `index`. Guard `index` because it raises ValueError for a missing value.
:::end

:::program medium | Sort by price | Exam practice
Write `by_price(items)` sorting `(name, price)` tuples from the highest price to the lowest.
:::starter
```python norun
def by_price(items):
    # write your code here
    pass

print(by_price([("Laptop", 850), ("Mouse", 25), ("Monitor", 300)]))
```
:::tests
```python norun
assert by_price([("Laptop", 850), ("Mouse", 25), ("Monitor", 300)]) == [("Laptop", 850), ("Monitor", 300), ("Mouse", 25)]
assert by_price([]) == []
```
:::solution
```python
def by_price(items):
    return sorted(items, key=lambda t: t[1], reverse=True)

print(by_price([("Laptop", 850), ("Mouse", 25), ("Monitor", 300)]))
```
:::explain
`key=lambda t: t[1]` sorts by the second item, and `reverse=True` puts the largest first.
:::end

:::program medium | Distance between points | Exam practice
Write `distance(p, q)` for two `(x, y)` tuples.
:::starter
```python norun
import math
def distance(p, q):
    # write your code here
    pass

print(distance((2, 3), (5, 7)))   # 5.0
```
:::tests
```python norun
assert distance((2, 3), (5, 7)) == 5.0
assert distance((0, 0), (0, 0)) == 0.0
```
:::solution
```python
import math

def distance(p, q):
    x1, y1 = p
    x2, y2 = q
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print(distance((2, 3), (5, 7)))   # 5.0
```
:::explain
Unpack each point into x and y, then apply the formula.
:::end

:::program medium | Unzip pairs | Exam practice
Write `unzip(pairs)` turning `[("a", 1), ("b", 2)]` into `(("a", "b"), (1, 2))`.
:::starter
```python norun
def unzip(pairs):
    # write your code here
    pass

print(unzip([("a", 1), ("b", 2), ("c", 3)]))   # (('a', 'b', 'c'), (1, 2, 3))
```
:::tests
```python norun
assert unzip([("a", 1), ("b", 2), ("c", 3)]) == (("a", "b", "c"), (1, 2, 3))
assert unzip([("x", 9)]) == (("x",), (9,))
```
:::solution
```python
def unzip(pairs):
    letters, numbers = zip(*pairs)
    return letters, numbers

print(unzip([("a", 1), ("b", 2), ("c", 3)]))   # (('a', 'b', 'c'), (1, 2, 3))
```
:::explain
`zip(*pairs)` passes each pair as a separate argument, and zip regroups them by position: a transpose.
:::end

:::program medium | Sum of inner tuples | Exam practice
Write `inner_sums(records)` returning a list with the sum of each inner tuple.
:::starter
```python norun
def inner_sums(records):
    # write your code here
    pass

print(inner_sums([(10, 20, 30), (5, 15), (100, 200)]))   # [60, 20, 300]
```
:::tests
```python norun
assert inner_sums([(10, 20, 30), (5, 15), (100, 200)]) == [60, 20, 300]
assert inner_sums([(), (1,)]) == [0, 1]
```
:::solution
```python
def inner_sums(records):
    return [sum(r) for r in records]

print(inner_sums([(10, 20, 30), (5, 15), (100, 200)]))   # [60, 20, 300]
```
:::explain
Inner tuples can have different lengths, and `sum` handles each one, including the empty tuple (0).
:::end

:::program hard | Top team | Exam practice
Write `top_team(scores)` for `(team, (scores…))` records, returning `(team, average)` with the average rounded to 2 decimals.
:::starter
```python norun
def top_team(scores):
    # write your code here
    pass

print(top_team([("A", (80, 90, 85)), ("B", (95, 88, 92)), ("C", (70, 75, 80))]))   # ('B', 91.67)
```
:::tests
```python norun
assert top_team([("A", (80, 90, 85)), ("B", (95, 88, 92)), ("C", (70, 75, 80))]) == ("B", 91.67)
assert top_team([("Solo", (50,))]) == ("Solo", 50.0)
```
:::solution
```python
def top_team(scores):
    averages = [(team, sum(s) / len(s)) for team, s in scores]
    team, avg = max(averages, key=lambda t: t[1])
    return team, round(avg, 2)

print(top_team([("A", (80, 90, 85)), ("B", (95, 88, 92)), ("C", (70, 75, 80))]))   # ('B', 91.67)
```
:::explain
Nested unpacking (`for team, s in scores`), a derived average per record, then `max` with `key=`. Round only at the end.
:::end

:::program hard | Merge and deduplicate | Exam practice
Write `merge(t1, t2)` returning a sorted tuple of the unique values from both.
:::starter
```python norun
def merge(t1, t2):
    # write your code here
    pass

print(merge((1, 2, 3, 4), (3, 4, 5, 6)))   # (1, 2, 3, 4, 5, 6)
```
:::tests
```python norun
assert merge((1, 2, 3, 4), (3, 4, 5, 6)) == (1, 2, 3, 4, 5, 6)
assert merge((), (2, 1, 2)) == (1, 2)
assert type(merge((1,), (2,))) is tuple
```
:::solution
```python
def merge(t1, t2):
    return tuple(sorted(set(t1) | set(t2)))

print(merge((1, 2, 3, 4), (3, 4, 5, 6)))   # (1, 2, 3, 4, 5, 6)
```
:::explain
Set union removes duplicates, `sorted` returns a list, and `tuple(...)` converts it to the requested type.
:::end
