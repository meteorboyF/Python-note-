SLUG = "prep-surprise-dicts"
TITLE = "Dictionaries & sets"
INTRO = "Counting, grouping, merging and looking things up: dictionaries and sets in action."

PROGS = [
S("Word frequency", "basic", "Write `word_freq(sentence)` (lowercase words). `word_freq(\"the cat and the hat\")` → `{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}`.",
  """
def word_freq(sentence):
    freq = {}
    for w in sentence.lower().split():
        freq[w] = freq.get(w, 0) + 1
    return freq

print(word_freq("the cat and the hat"))
""", """
assert word_freq("the cat and the hat") == {"the": 2, "cat": 1, "and": 1, "hat": 1}
assert word_freq("") == {}
assert word_freq("A a A")["a"] == 3
""", "The counting pattern: `freq.get(w, 0) + 1`."),

S("Above-average students", "basic", "Write `above_average(scores)` returning the names with a score above the average, in dict order.",
  """
def above_average(scores):
    avg = sum(scores.values()) / len(scores)
    return [name for name, s in scores.items() if s > avg]

print(above_average({"Ada": 90, "Bob": 70, "Cy": 85}))   # ['Ada', 'Cy']
""", """
assert above_average({"Ada": 90, "Bob": 70, "Cy": 85}) == ["Ada", "Cy"]
assert above_average({"x": 5, "y": 5}) == []
""", "`.values()` for the average, `.items()` for the (name, score) pairs."),

S("Invert a dictionary", "basic", "Write `invert(d)` swapping keys and values.",
  """
def invert(d):
    return {v: k for k, v in d.items()}

print(invert({"BD": "Dhaka", "JP": "Tokyo"}))   # {'Dhaka': 'BD', 'Tokyo': 'JP'}
""", """
assert invert({"BD": "Dhaka", "JP": "Tokyo"}) == {"Dhaka": "BD", "Tokyo": "JP"}
assert invert({}) == {}
""", "A dict comprehension with the roles swapped. If two keys share a value, the last one wins."),

S("Merge and add", "basic", "Write `merge_add(a, b)` merging two count dicts, adding shared keys, without changing `a`.",
  """
def merge_add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return out

print(merge_add({"x": 1, "y": 2}, {"y": 3, "z": 4}))   # {'x': 1, 'y': 5, 'z': 4}
""", """
a = {"x": 1, "y": 2}
assert merge_add(a, {"y": 3, "z": 4}) == {"x": 1, "y": 5, "z": 4}
assert a == {"x": 1, "y": 2}
""", "Copy first (`dict(a)`), because `out = a` would be an alias. Then add each of b's counts with `get`."),

S("Common and unique elements", "basic", "Write `compare(a, b)` returning `(common, only_a)` as **sorted lists**. `compare([1, 2, 3, 4], [3, 4, 5])` → `([3, 4], [1, 2])`.",
  """
def compare(a, b):
    sa, sb = set(a), set(b)
    return sorted(sa & sb), sorted(sa - sb)

print(compare([1, 2, 3, 4], [3, 4, 5]))   # ([3, 4], [1, 2])
""", """
assert compare([1, 2, 3, 4], [3, 4, 5]) == ([3, 4], [1, 2])
assert compare([], [1]) == ([], [])
""", "Set operators: `&` is intersection and `-` is difference."),

S("Group by first letter", "medium", "Write `group_by_letter(words)`. `group_by_letter([\"apple\", \"ant\", \"bat\"])` → `{'a': ['apple', 'ant'], 'b': ['bat']}`.",
  """
def group_by_letter(words):
    groups = {}
    for w in words:
        groups.setdefault(w[0], []).append(w)
    return groups

print(group_by_letter(["apple", "ant", "bat"]))
""", """
assert group_by_letter(["apple", "ant", "bat"]) == {"a": ["apple", "ant"], "b": ["bat"]}
assert group_by_letter([]) == {}
""", "`setdefault(key, [])` returns the existing list or inserts a new empty one, so `.append` always works."),

S("Most frequent element", "medium", "Write `most_frequent(items)` returning the element that appears most (the first to reach that count on ties).",
  """
def most_frequent(items):
    counts = {}
    for x in items:
        counts[x] = counts.get(x, 0) + 1
    return max(counts, key=counts.get)

print(most_frequent([3, 1, 3, 2, 1, 3]))   # 3
""", """
assert most_frequent([3, 1, 3, 2, 1, 3]) == 3
assert most_frequent(["a", "b", "b", "a"]) == "a"
""", "Count, then `max(counts, key=counts.get)` picks the key with the largest count. Dicts keep insertion order, so ties go to the first seen."),

S("Student report from tuples", "medium", "Given `(name, subject, mark)` records, write `averages(records)` returning `{name: average}` rounded to 2 decimals.",
  """
def averages(records):
    totals = {}
    for name, subject, mark in records:
        totals.setdefault(name, []).append(mark)
    return {name: round(sum(m) / len(m), 2) for name, m in totals.items()}

print(averages([("Ada", "math", 90), ("Ada", "eng", 81), ("Bob", "math", 70)]))   # {'Ada': 85.5, 'Bob': 70.0}
""", """
assert averages([("Ada", "math", 90), ("Ada", "eng", 81), ("Bob", "math", 70)]) == {"Ada": 85.5, "Bob": 70.0}
assert averages([]) == {}
""", "Group the marks per student first, then turn each list into an average with a dict comprehension."),

S("Top k salaries", "hard", "Write `top_k(salaries, k)` returning the top k `(name, salary)` pairs, highest first.",
  """
def top_k(salaries, k):
    return sorted(salaries.items(), key=lambda kv: kv[1], reverse=True)[:k]

print(top_k({"Zara": 55000, "Kabir": 72000, "Sadia": 81000}, 2))   # [('Sadia', 81000), ('Kabir', 72000)]
""", """
assert top_k({"Zara": 55000, "Kabir": 72000, "Sadia": 81000}, 2) == [("Sadia", 81000), ("Kabir", 72000)]
assert top_k({}, 3) == []
""", "Sort the `(key, value)` items by value in reverse, then slice the first k."),

S("First non-repeating character", "hard", "Write `first_unique(s)` returning the first character that appears exactly once, or None.",
  """
def first_unique(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None

print(first_unique("swiss"))   # w
""", """
assert first_unique("swiss") == "w"
assert first_unique("aabb") is None
assert first_unique("x") == "x"
""", "Two passes: count everything first, then walk the string **in order** and return the first character with count 1."),
]
