# 🎁 Surprise · Dictionaries & sets

Counting, grouping, merging and looking things up: dictionaries and sets in action.

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Word frequency | Exam practice
Write `word_freq(sentence)` (lowercase words). `word_freq("the cat and the hat")` → `{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}`.
:::starter
```python norun
def word_freq(sentence):
    # write your code here
    pass

print(word_freq("the cat and the hat"))
```
:::tests
```python norun
assert word_freq("the cat and the hat") == {"the": 2, "cat": 1, "and": 1, "hat": 1}
assert word_freq("") == {}
assert word_freq("A a A")["a"] == 3
```
:::solution
```python
def word_freq(sentence):
    freq = {}
    for w in sentence.lower().split():
        freq[w] = freq.get(w, 0) + 1
    return freq

print(word_freq("the cat and the hat"))
```
:::explain
The counting pattern: `freq.get(w, 0) + 1`.
:::end

:::program basic | Above-average students | Exam practice
Write `above_average(scores)` returning the names with a score above the average, in dict order.
:::starter
```python norun
def above_average(scores):
    # write your code here
    pass

print(above_average({"Ada": 90, "Bob": 70, "Cy": 85}))   # ['Ada', 'Cy']
```
:::tests
```python norun
assert above_average({"Ada": 90, "Bob": 70, "Cy": 85}) == ["Ada", "Cy"]
assert above_average({"x": 5, "y": 5}) == []
```
:::solution
```python
def above_average(scores):
    avg = sum(scores.values()) / len(scores)
    return [name for name, s in scores.items() if s > avg]

print(above_average({"Ada": 90, "Bob": 70, "Cy": 85}))   # ['Ada', 'Cy']
```
:::explain
`.values()` for the average, `.items()` for the (name, score) pairs.
:::end

:::program basic | Invert a dictionary | Exam practice
Write `invert(d)` swapping keys and values.
:::starter
```python norun
def invert(d):
    # write your code here
    pass

print(invert({"BD": "Dhaka", "JP": "Tokyo"}))   # {'Dhaka': 'BD', 'Tokyo': 'JP'}
```
:::tests
```python norun
assert invert({"BD": "Dhaka", "JP": "Tokyo"}) == {"Dhaka": "BD", "Tokyo": "JP"}
assert invert({}) == {}
```
:::solution
```python
def invert(d):
    return {v: k for k, v in d.items()}

print(invert({"BD": "Dhaka", "JP": "Tokyo"}))   # {'Dhaka': 'BD', 'Tokyo': 'JP'}
```
:::explain
A dict comprehension with the roles swapped. If two keys share a value, the last one wins.
:::end

:::program basic | Merge and add | Exam practice
Write `merge_add(a, b)` merging two count dicts, adding shared keys, without changing `a`.
:::starter
```python norun
def merge_add(a, b):
    # write your code here
    pass

print(merge_add({"x": 1, "y": 2}, {"y": 3, "z": 4}))   # {'x': 1, 'y': 5, 'z': 4}
```
:::tests
```python norun
a = {"x": 1, "y": 2}
assert merge_add(a, {"y": 3, "z": 4}) == {"x": 1, "y": 5, "z": 4}
assert a == {"x": 1, "y": 2}
```
:::solution
```python
def merge_add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return out

print(merge_add({"x": 1, "y": 2}, {"y": 3, "z": 4}))   # {'x': 1, 'y': 5, 'z': 4}
```
:::explain
Copy first (`dict(a)`), because `out = a` would be an alias. Then add each of b's counts with `get`.
:::end

:::program basic | Common and unique elements | Exam practice
Write `compare(a, b)` returning `(common, only_a)` as **sorted lists**. `compare([1, 2, 3, 4], [3, 4, 5])` → `([3, 4], [1, 2])`.
:::starter
```python norun
def compare(a, b):
    # write your code here
    pass

print(compare([1, 2, 3, 4], [3, 4, 5]))   # ([3, 4], [1, 2])
```
:::tests
```python norun
assert compare([1, 2, 3, 4], [3, 4, 5]) == ([3, 4], [1, 2])
assert compare([], [1]) == ([], [])
```
:::solution
```python
def compare(a, b):
    sa, sb = set(a), set(b)
    return sorted(sa & sb), sorted(sa - sb)

print(compare([1, 2, 3, 4], [3, 4, 5]))   # ([3, 4], [1, 2])
```
:::explain
Set operators: `&` is intersection and `-` is difference.
:::end

:::program medium | Group by first letter | Exam practice
Write `group_by_letter(words)`. `group_by_letter(["apple", "ant", "bat"])` → `{'a': ['apple', 'ant'], 'b': ['bat']}`.
:::starter
```python norun
def group_by_letter(words):
    # write your code here
    pass

print(group_by_letter(["apple", "ant", "bat"]))
```
:::tests
```python norun
assert group_by_letter(["apple", "ant", "bat"]) == {"a": ["apple", "ant"], "b": ["bat"]}
assert group_by_letter([]) == {}
```
:::solution
```python
def group_by_letter(words):
    groups = {}
    for w in words:
        groups.setdefault(w[0], []).append(w)
    return groups

print(group_by_letter(["apple", "ant", "bat"]))
```
:::explain
`setdefault(key, [])` returns the existing list or inserts a new empty one, so `.append` always works.
:::end

:::program medium | Most frequent element | Exam practice
Write `most_frequent(items)` returning the element that appears most (the first to reach that count on ties).
:::starter
```python norun
def most_frequent(items):
    # write your code here
    pass

print(most_frequent([3, 1, 3, 2, 1, 3]))   # 3
```
:::tests
```python norun
assert most_frequent([3, 1, 3, 2, 1, 3]) == 3
assert most_frequent(["a", "b", "b", "a"]) == "a"
```
:::solution
```python
def most_frequent(items):
    counts = {}
    for x in items:
        counts[x] = counts.get(x, 0) + 1
    return max(counts, key=counts.get)

print(most_frequent([3, 1, 3, 2, 1, 3]))   # 3
```
:::explain
Count, then `max(counts, key=counts.get)` picks the key with the largest count. Dicts keep insertion order, so ties go to the first seen.
:::end

:::program medium | Student report from tuples | Exam practice
Given `(name, subject, mark)` records, write `averages(records)` returning `{name: average}` rounded to 2 decimals.
:::starter
```python norun
def averages(records):
    # write your code here
    pass

print(averages([("Ada", "math", 90), ("Ada", "eng", 81), ("Bob", "math", 70)]))   # {'Ada': 85.5, 'Bob': 70.0}
```
:::tests
```python norun
assert averages([("Ada", "math", 90), ("Ada", "eng", 81), ("Bob", "math", 70)]) == {"Ada": 85.5, "Bob": 70.0}
assert averages([]) == {}
```
:::solution
```python
def averages(records):
    totals = {}
    for name, subject, mark in records:
        totals.setdefault(name, []).append(mark)
    return {name: round(sum(m) / len(m), 2) for name, m in totals.items()}

print(averages([("Ada", "math", 90), ("Ada", "eng", 81), ("Bob", "math", 70)]))   # {'Ada': 85.5, 'Bob': 70.0}
```
:::explain
Group the marks per student first, then turn each list into an average with a dict comprehension.
:::end

:::program hard | Top k salaries | Exam practice
Write `top_k(salaries, k)` returning the top k `(name, salary)` pairs, highest first.
:::starter
```python norun
def top_k(salaries, k):
    # write your code here
    pass

print(top_k({"Zara": 55000, "Kabir": 72000, "Sadia": 81000}, 2))   # [('Sadia', 81000), ('Kabir', 72000)]
```
:::tests
```python norun
assert top_k({"Zara": 55000, "Kabir": 72000, "Sadia": 81000}, 2) == [("Sadia", 81000), ("Kabir", 72000)]
assert top_k({}, 3) == []
```
:::solution
```python
def top_k(salaries, k):
    return sorted(salaries.items(), key=lambda kv: kv[1], reverse=True)[:k]

print(top_k({"Zara": 55000, "Kabir": 72000, "Sadia": 81000}, 2))   # [('Sadia', 81000), ('Kabir', 72000)]
```
:::explain
Sort the `(key, value)` items by value in reverse, then slice the first k.
:::end

:::program hard | First non-repeating character | Exam practice
Write `first_unique(s)` returning the first character that appears exactly once, or None.
:::starter
```python norun
def first_unique(s):
    # write your code here
    pass

print(first_unique("swiss"))   # w
```
:::tests
```python norun
assert first_unique("swiss") == "w"
assert first_unique("aabb") is None
assert first_unique("x") == "x"
```
:::solution
```python
def first_unique(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None

print(first_unique("swiss"))   # w
```
:::explain
Two passes: count everything first, then walk the string **in order** and return the first character with count 1.
:::end
