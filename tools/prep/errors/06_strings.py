SLUG = "prep-errors-strings"
TITLE = "Strings"
INTRO = """
Errors in this topic: **strings are immutable** (`s[0] = ...` fails), methods return **new** strings (`s.upper()` alone does nothing), **index out of range**, slicing off-by-one, `split`/`join` argument order, and comparing with different case.
"""

PROBLEMS = [
P("Uppercase a word", "basic",
  "Print `HELLO`.",
  """
word = "hello"
word = word.upper()
print(word)
""",
  [(2, "word.upper()", "Strings are immutable: `upper()` **returns a new string**. Without assigning it, `word` stays `hello`.")]),

P("First and last character", "basic",
  "Print the first and last letters of `python`: `p n`.",
  """
s = "python"
print(s[0], s[-1])
""",
  [(2, "print(s[1], s[len(s)])", "Indexes start at **0**, so the first letter is `s[0]`. The last index is `len(s) - 1` (or `-1`), and `s[len(s)]` raises **IndexError**.")]),

P("Change a letter", "basic",
  "Change `cat` to `bat` and print it.",
  """
s = "cat"
s = "b" + s[1:]
print(s)
""",
  [(2, 's[0] = "b"', "Strings are **immutable**: item assignment raises **TypeError**. Build a new string instead.")]),

P("Reverse a string", "basic",
  "Print `olleh`.",
  """
s = "hello"
print(s[::-1])
""",
  [(2, "print(s.reverse())", "Strings have **no `reverse()` method** (AttributeError). Slice with step -1: `s[::-1]`.")]),

P("Count a letter", "basic",
  "Print how many times `a` appears in `banana` (3).",
  """
s = "banana"
print(s.count("a"))
""",
  [(2, "print(s.count(a))", "`a` without quotes is a **variable name** (NameError). The letter is the string `\"a\"`.")]),

P("Join words", "medium",
  "Join `['I', 'love', 'Python']` into `I love Python`.",
  """
words = ["I", "love", "Python"]
sentence = " ".join(words)
print(sentence)
""",
  [(2, 'sentence = words.join(" ")', "`join` is a method of the **separator string**, not of the list: `\" \".join(words)` (AttributeError: 'list' object has no attribute 'join').")]),

P("Split a sentence", "medium",
  "Print the number of words in `the quick brown fox` (4).",
  """
s = "the quick brown fox"
words = s.split()
print(len(words))
""",
  [(3, "print(len(s))", "`len(s)` counts **characters** (19), not words. Count the list from `split()`.")]),

P("Substring", "medium",
  "Print `gram` from `programming`.",
  """
s = "programming"
print(s[3:7])
""",
  [(2, "print(s[3:6])", "The slice stop is **excluded**: `s[3:6]` is `gra`. To get 4 characters from index 3, stop at 7.")]),

P("Palindrome check", "medium",
  "Print `True` for `Racecar` (ignore case).",
  """
s = "Racecar"
t = s.lower()
print(t == t[::-1])
""",
  [(2, "t = s", "Without lowercasing, `Racecar` reversed is `racecaR`, which isn't equal. Normalise case first."),
   (3, "print(t = t[::-1])", "`=` inside a call is a **keyword argument** (TypeError: 'print' got an unexpected keyword argument 't'). Comparison is `==`.")]),

P("Strip and compare", "medium",
  "The user types `  yes  `. Print `confirmed`.",
  """
answer = input()
if answer.strip() == "yes":
    print("confirmed")
else:
    print("not confirmed")
""",
  [(2, 'if answer == "yes":', "The input has spaces around it, so it doesn't equal `\"yes\"`. Use `.strip()` first.")],
  stdin="  yes  "),

P("Number in a string", "medium",
  "Print `Total: 15` from the text `\"10\"` plus 5.",
  """
text = "10"
total = int(text) + 5
print("Total: " + str(total))
""",
  [(2, "total = text + 5", "You can't add a str and an int (**TypeError**). Convert with `int(text)`."),
   (3, 'print("Total: " + total)', "And now the reverse: convert the number back with `str()` (or use an f-string).")]),

P("Capitalise every word", "hard",
  "Print `Hello Big World`.",
  """
s = "hello big world"
words = s.split()
result = []
for w in words:
    result.append(w[0].upper() + w[1:])
print(" ".join(result))
""",
  [(5, "    result.append(w[0].upper + w[1:])", "`upper` without `()` is the **method object**, not a call (TypeError: unsupported operand type(s) for +)."),
   (6, "print(result)", "This prints the **list** `['Hello', ...]`. Join it into a string first.")]),

P("Count words that start with a vowel", "hard",
  "Print 2 for `apple banana orange kiwi`.",
  """
s = "apple banana orange kiwi"
count = 0
for word in s.split():
    if word[0] in "aeiou":
        count += 1
print(count)
""",
  [(3, "for word in s:", "Looping over a string gives **characters**, not words. Use `s.split()`."),
   (4, '    if word[0] in "aeiou"', "Missing colon (SyntaxError).")]),

P("Replace characters", "hard",
  "Replace every space with `_`: `snake_case_name`.",
  """
s = "snake case name"
s = s.replace(" ", "_")
print(s)
""",
  [(2, 's.replace("_", " ")', "Two errors: the arguments are in the wrong order (`replace(old, new)`), and the result isn't **stored**, because strings never change in place.")]),

P("Character frequency", "hard",
  "Print the count of each letter in `aab`: `{'a': 2, 'b': 1}`.",
  """
s = "aab"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)
""",
  [(4, "    freq[ch] += 1", "The first time a letter appears it's **not in the dict yet** (KeyError). Use `freq.get(ch, 0) + 1`.")]),
]
