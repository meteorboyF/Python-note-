SLUG = "prep-errors-dicts"
TITLE = "Dictionaries & sets"
INTRO = """
Errors in this topic: **KeyError** on missing keys (use `.get`), looping over a dict gives **keys**, `.items()` for pairs, unhashable (mutable) keys, changing a dict's size while looping, `{}` being an empty **dict** (not a set), and sets having no indexing.
"""

PROBLEMS = [
P("Look up a phone number", "basic",
  "Print Ada's number.",
  """
phones = {"Ada": "0171", "Linus": "0181"}
print(phones["Ada"])
""",
  [(1, 'phones = {"Ada": "0171", "Linus" "0181"}', "Each pair needs a **colon** between key and value (SyntaxError)."),
   (2, 'print(phones[Ada])', "`Ada` without quotes is a variable name (NameError). The key is the string `\"Ada\"`.")]),

P("Missing key", "basic",
  "Print the stock of grapes, or 0 if there are none.",
  """
stock = {"apple": 10, "banana": 6}
print(stock.get("grape", 0))
""",
  [(2, 'print(stock["grape"])', "`d[key]` raises **KeyError** for a missing key. `get(key, default)` returns the default instead.")]),

P("Add and update", "basic",
  "Add `mango: 5`, then add 2 more apples. Print the dict.",
  """
stock = {"apple": 10}
stock["mango"] = 5
stock["apple"] += 2
print(stock)
""",
  [(2, "stock.add(\"mango\", 5)", "Dicts have **no `add` method** (AttributeError). Assign with `stock[\"mango\"] = 5`."),]),

P("Loop over pairs", "basic",
  "Print every `name score` pair.",
  """
scores = {"Ada": 90, "Bob": 75}
for name, score in scores.items():
    print(name, score)
""",
  [(2, "for name, score in scores:", "Looping over a dict gives only the **keys**, and a key string can't unpack into two names (ValueError). Use `.items()`."),]),

P("Count words", "basic",
  "Count each word in `a b a`: `{'a': 2, 'b': 1}`.",
  """
counts = {}
for w in "a b a".split():
    counts[w] = counts.get(w, 0) + 1
print(counts)
""",
  [(3, "    counts[w] += 1", "The first time a word appears it isn't a key yet (**KeyError**). Use `counts.get(w, 0) + 1`.")]),

P("Empty set", "medium",
  "Create an empty set, add 3, and print `{3}`.",
  """
s = set()
s.add(3)
print(s)
""",
  [(1, "s = {}", "`{}` is an empty **dict**, not a set, and dicts have no `.add` (AttributeError). Use `set()`.")]),

P("Unique values", "medium",
  "Print the number of distinct values in `[1, 2, 2, 3, 3, 3]`: 3.",
  """
nums = [1, 2, 2, 3, 3, 3]
print(len(set(nums)))
""",
  [(2, "print(len(nums))", "`len(nums)` counts every item (6). Convert to a `set` to drop duplicates.")]),

P("Set has no index", "medium",
  "Print the smallest element of `{5, 1, 9}`.",
  """
s = {5, 1, 9}
print(min(s))
""",
  [(2, "print(s[0])", "Sets are **unordered**, so they can't be indexed (TypeError: 'set' object is not subscriptable). Use `min(s)`.")]),

P("List as a key", "medium",
  "Store a distance for the point (0, 0) and print it.",
  """
dist = {}
dist[(0, 0)] = 0
print(dist[(0, 0)])
""",
  [(2, "dist[[0, 0]] = 0", "A **list is mutable, so it's unhashable** and can't be a dict key (TypeError). Use a tuple."),
   (3, "print(dist[[0, 0]])", "Same problem when reading it.")]),

P("Sort by value", "medium",
  "Print the subjects sorted by mark, highest first: `[('Physics', 92), ('Math', 78)]`.",
  """
marks = {"Math": 78, "Physics": 92}
ranked = sorted(marks.items(), key=lambda kv: kv[1], reverse=True)
print(ranked)
""",
  [(2, "ranked = sorted(marks, key=lambda kv: kv[1], reverse=True)", "Sorting the dict sorts its **keys** (strings), and `kv[1]` becomes the 2nd *letter*. Sort `marks.items()` to get (key, value) pairs."),]),

P("Delete while looping", "hard",
  "Remove every item with a quantity of 0: print `{'pen': 3}`.",
  """
stock = {"pen": 3, "ink": 0, "cap": 0}
stock = {k: v for k, v in stock.items() if v > 0}
print(stock)
""",
  [(2, "for k in stock:\n    if stock[k] == 0:\n        del stock[k]", "Deleting keys while looping over the same dict raises **RuntimeError: dictionary changed size during iteration**. Build a new dict (or loop over `list(stock)`).")]),

P("Merge, summing counts", "hard",
  "Merge two inventories, adding the quantities: `{'a': 3, 'b': 5, 'c': 1}`.",
  """
s1 = {"a": 1, "b": 2}
s2 = {"a": 2, "b": 3, "c": 1}
merged = dict(s1)
for k, v in s2.items():
    merged[k] = merged.get(k, 0) + v
print(merged)
""",
  [(3, "merged = s1", "That's an **alias**, not a copy: `s1` would be changed too. Use `dict(s1)` or `s1.copy()`."),
   (5, "    merged[k] = v", "This **replaces** the quantity instead of adding to it.")]),

P("Invert a dictionary", "hard",
  "Swap keys and values: `{'Dhaka': 'BD', 'Tokyo': 'JP'}`.",
  """
capitals = {"BD": "Dhaka", "JP": "Tokyo"}
inverted = {v: k for k, v in capitals.items()}
print(inverted)
""",
  [(2, "inverted = {v: k for k, v in capitals}", "Iterating a dict gives keys only, and a 2-letter key like `\"BD\"` gets unpacked into `k = 'B'`, `v = 'D'`. Use `.items()`."),]),

P("Set operations", "hard",
  "Print the students in both clubs (`{'Ada'}`) and in either club (sorted): `['Ada', 'Bob', 'Cy']`.",
  """
chess = {"Ada", "Bob"}
music = {"Ada", "Cy"}
print(chess & music)
print(sorted(chess | music))
""",
  [(3, "print(chess and music)", "`and` is the **logical** operator: it returns `music` itself. Intersection is `&`."),
   (4, "print(sorted(chess + music))", "Sets don't support `+` (TypeError). Union is `|`.")]),

P("Nested dictionary average", "hard",
  "Print each student's average: `{'Amina': 85.0, 'Tariq': 80.0}`.",
  """
students = {"Amina": {"math": 90, "eng": 80}, "Tariq": {"math": 75, "eng": 85}}
avg = {}
for name, subj in students.items():
    avg[name] = sum(subj.values()) / len(subj)
print(avg)
""",
  [(4, "    avg[name] = sum(subj) / len(subj)", "`sum(subj)` tries to add the **keys** (strings): TypeError. Sum `subj.values()`."),]),
]
