SLUG = "prep-errors-sets"
TITLE = "Sets"
INTRO = """
Errors in this topic: `{}` is an empty **dict** (use `set()`), sets are **unordered** (no indexing or slicing), `add` vs `update`, `remove` vs `discard`, set operators (`&`, `|`, `-`, `^`), and mutable items (lists) inside a set.
"""

PROBLEMS = [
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

P("Add vs append", "basic",
  "Add 4 to the set and print `{1, 2, 3, 4}`.",
  """
s = {1, 2, 3}
s.add(4)
print(s)
""",
  [(2, "s.append(4)", "Sets have **no `append`** (AttributeError): they're unordered, so there's no \"end\". Use `add`.")]),

P("Duplicates disappear", "basic",
  "Print the number of different colours: 3.",
  """
colours = ["red", "blue", "red", "green", "blue"]
unique = set(colours)
print(len(unique))
""",
  [(2, "unique = {colours}", "`{colours}` tries to put the **list itself** inside a set, and lists are unhashable (TypeError). Convert with `set(colours)`.")]),

P("Membership", "basic",
  "Print `allowed` because `\"ada\"` is in the set of users.",
  """
users = {"ada", "bob"}
if "ada" in users:
    print("allowed")
""",
  [(2, 'if users.contains("ada"):', "Sets have no `contains` method (AttributeError). Use `in` (which is O(1) for sets).")]),

P("remove vs discard", "medium",
  "Remove `\"cy\"` if present (it isn't), then print the set's size: 2.",
  """
users = {"ada", "bob"}
users.discard("cy")
print(len(users))
""",
  [(2, 'users.remove("cy")', "`remove` raises **KeyError** when the item is missing. `discard` removes it only if present, with no error.")]),

P("Union", "medium",
  "Combine two clubs and print the sorted members: `['ada', 'bob', 'cy']`.",
  """
chess = {"ada", "bob"}
music = {"bob", "cy"}
print(sorted(chess | music))
""",
  [(3, "print(sorted(chess + music))", "Sets don't support `+` (TypeError). Union is `|` (or `.union()`).")]),

P("Difference", "medium",
  "Print the students who do chess but not music: `{'ada'}`.",
  """
chess = {"ada", "bob"}
music = {"bob", "cy"}
print(chess - music)
""",
  [(3, "print(music - chess)", "Difference is **not symmetric**: `music - chess` gives `{'cy'}`, the ones in music but not chess.")]),

P("Add several items", "medium",
  "Add 4 and 5 to the set and print its size: 5.",
  """
s = {1, 2, 3}
s.update([4, 5])
print(len(s))
""",
  [(2, "s.add([4, 5])", "`add` takes **one** item, and a list is unhashable (TypeError). `update` adds every item of an iterable.")]),

P("Sorted output", "hard",
  "Print the unique letters of `banana` in alphabetical order: `['a', 'b', 'n']`.",
  """
letters = set("banana")
print(sorted(letters))
""",
  [(2, "print(letters.sort())", "Sets are unordered and have **no `sort` method** (AttributeError). `sorted(letters)` returns a sorted **list**.")]),

P("Symmetric difference", "hard",
  "Print the numbers in exactly one of the two sets: `[1, 4]`.",
  """
a = {1, 2, 3}
b = {2, 3, 4}
print(sorted(a ^ b))
""",
  [(3, "print(sorted(a & b))", "`&` is the **intersection** (in both: `[2, 3]`). In exactly one is the symmetric difference `^`.")]),

P("First element of a set", "hard",
  "Print the smallest of `{8, 3, 5}`: 3.",
  """
s = {8, 3, 5}
print(min(s))
""",
  [(2, "print(s[0])", "Sets can't be indexed: there's no \"first\" element (TypeError: 'set' object is not subscriptable). Use `min(s)`.")]),

P("Sets in a loop", "hard",
  "Collect the distinct word lengths of `\"a bb cc ddd\"` and print them sorted: `[1, 2, 3]`.",
  """
lengths = set()
for w in "a bb cc ddd".split():
    lengths.add(len(w))
print(sorted(lengths))
""",
  [(1, "lengths = {}", "`{}` is an empty **dict**, which has no `.add` (AttributeError). An empty set is `set()`."),
   (3, "    lengths.add(len)", "This adds the **function** `len` itself, not the word's length. Call it: `len(w)`.")]),
]
