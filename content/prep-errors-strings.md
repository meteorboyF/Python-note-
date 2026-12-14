# 🐞 Error finding · Strings

Errors in this topic: **strings are immutable** (`s[0] = ...` fails), methods return **new** strings (`s.upper()` alone does nothing), **index out of range**, slicing off-by-one, `split`/`join` argument order, and comparing with different case.

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Uppercase a word | 1 error
**Task:** Print `HELLO`.

```python bug
word = "hello"
word.upper()
print(word)
```

Expected output (after fixing):

```text
HELLO
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
hello
```

instead of

```text
HELLO
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `word.upper()` | `word = word.upper()` | Strings are immutable: `upper()` **returns a new string**. Without assigning it, `word` stays `hello`. |
:::fixed
```python
word = "hello"
word = word.upper()
print(word)
```
:::end

:::problem basic | First and last character | 1 error
**Task:** Print the first and last letters of `python`: `p n`.

```python bug
s = "python"
print(s[1], s[len(s)])
```

Expected output (after fixing):

```text
p n
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`IndexError: string index out of range (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(s[1], s[len(s)])` | `print(s[0], s[-1])` | Indexes start at **0**, so the first letter is `s[0]`. The last index is `len(s) - 1` (or `-1`), and `s[len(s)]` raises **IndexError**. |
:::fixed
```python
s = "python"
print(s[0], s[-1])
```
:::end

:::problem basic | Change a letter | 1 error
**Task:** Change `cat` to `bat` and print it.

```python bug
s = "cat"
s[0] = "b"
print(s)
```

Expected output (after fixing):

```text
bat
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: 'str' object does not support item assignment (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `s[0] = "b"` | `s = "b" + s[1:]` | Strings are **immutable**: item assignment raises **TypeError**. Build a new string instead. |
:::fixed
```python
s = "cat"
s = "b" + s[1:]
print(s)
```
:::end

:::problem basic | Reverse a string | 1 error
**Task:** Print `olleh`.

```python bug
s = "hello"
print(s.reverse())
```

Expected output (after fixing):

```text
olleh
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'str' object has no attribute 'reverse' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(s.reverse())` | `print(s[::-1])` | Strings have **no `reverse()` method** (AttributeError). Slice with step -1: `s[::-1]`. |
:::fixed
```python
s = "hello"
print(s[::-1])
```
:::end

:::problem basic | Count a letter | 1 error
**Task:** Print how many times `a` appears in `banana` (3).

```python bug
s = "banana"
print(s.count(a))
```

Expected output (after fixing):

```text
3
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'a' is not defined (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(s.count(a))` | `print(s.count("a"))` | `a` without quotes is a **variable name** (NameError). The letter is the string `"a"`. |
:::fixed
```python
s = "banana"
print(s.count("a"))
```
:::end

:::problem medium | Join words | 1 error
**Task:** Join `['I', 'love', 'Python']` into `I love Python`.

```python bug
words = ["I", "love", "Python"]
sentence = words.join(" ")
print(sentence)
```

Expected output (after fixing):

```text
I love Python
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`AttributeError: 'list' object has no attribute 'join' (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `sentence = words.join(" ")` | `sentence = " ".join(words)` | `join` is a method of the **separator string**, not of the list: `" ".join(words)` (AttributeError: 'list' object has no attribute 'join'). |
:::fixed
```python
words = ["I", "love", "Python"]
sentence = " ".join(words)
print(sentence)
```
:::end

:::problem medium | Split a sentence | 1 error
**Task:** Print the number of words in `the quick brown fox` (4).

```python bug
s = "the quick brown fox"
words = s.split()
print(len(s))
```

Expected output (after fixing):

```text
4
```
:::hint
There is **1** error. Check line 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
19
```

instead of

```text
4
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `print(len(s))` | `print(len(words))` | `len(s)` counts **characters** (19), not words. Count the list from `split()`. |
:::fixed
```python
s = "the quick brown fox"
words = s.split()
print(len(words))
```
:::end

:::problem medium | Substring | 1 error
**Task:** Print `gram` from `programming`.

```python bug
s = "programming"
print(s[3:6])
```

Expected output (after fixing):

```text
gram
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
gra
```

instead of

```text
gram
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `print(s[3:6])` | `print(s[3:7])` | The slice stop is **excluded**: `s[3:6]` is `gra`. To get 4 characters from index 3, stop at 7. |
:::fixed
```python
s = "programming"
print(s[3:7])
```
:::end

:::problem medium | Palindrome check | 2 errors
**Task:** Print `True` for `Racecar` (ignore case).

```python bug
s = "Racecar"
t = s
print(t = t[::-1])
```

Expected output (after fixing):

```text
True
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: print() got an unexpected keyword argument 't' (line 3)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `t = s` | `t = s.lower()` | Without lowercasing, `Racecar` reversed is `racecaR`, which isn't equal. Normalise case first. |
| 3 | `print(t = t[::-1])` | `print(t == t[::-1])` | `=` inside a call is a **keyword argument** (TypeError: 'print' got an unexpected keyword argument 't'). Comparison is `==`. |
:::fixed
```python
s = "Racecar"
t = s.lower()
print(t == t[::-1])
```
:::end

:::problem medium | Strip and compare | 1 error
**Task:** The user types `  yes  `. Print `confirmed`.

```python bug in:++yes++
answer = input()
if answer == "yes":
    print("confirmed")
else:
    print("not confirmed")
```

Input typed by the user: `  yes  `

Expected output (after fixing):

```text
confirmed
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
not confirmed
```

instead of

```text
confirmed
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `if answer == "yes":` | `if answer.strip() == "yes":` | The input has spaces around it, so it doesn't equal `"yes"`. Use `.strip()` first. |
:::fixed
```python in:++yes++
answer = input()
if answer.strip() == "yes":
    print("confirmed")
else:
    print("not confirmed")
```
:::end

:::problem medium | Number in a string | 2 errors
**Task:** Print `Total: 15` from the text `"10"` plus 5.

```python bug
text = "10"
total = text + 5
print("Total: " + total)
```

Expected output (after fixing):

```text
Total: 15
```
:::hint
There are **2** errors. Check lines 2, 3.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: can only concatenate str (not "int") to str (line 2)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `total = text + 5` | `total = int(text) + 5` | You can't add a str and an int (**TypeError**). Convert with `int(text)`. |
| 3 | `print("Total: " + total)` | `print("Total: " + str(total))` | And now the reverse: convert the number back with `str()` (or use an f-string). |
:::fixed
```python
text = "10"
total = int(text) + 5
print("Total: " + str(total))
```
:::end

:::problem hard | Capitalise every word | 2 errors
**Task:** Print `Hello Big World`.

```python bug
s = "hello big world"
words = s.split()
result = []
for w in words:
    result.append(w[0].upper + w[1:])
print(result)
```

Expected output (after fixing):

```text
Hello Big World
```
:::hint
There are **2** errors. Check lines 5, 6.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: unsupported operand type(s) for +: 'builtin_function_or_method' and 'str' (line 5)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 5 | `    result.append(w[0].upper + w[1:])` | `    result.append(w[0].upper() + w[1:])` | `upper` without `()` is the **method object**, not a call (TypeError: unsupported operand type(s) for +). |
| 6 | `print(result)` | `print(" ".join(result))` | This prints the **list** `['Hello', ...]`. Join it into a string first. |
:::fixed
```python
s = "hello big world"
words = s.split()
result = []
for w in words:
    result.append(w[0].upper() + w[1:])
print(" ".join(result))
```
:::end

:::problem hard | Count words that start with a vowel | 2 errors
**Task:** Print 2 for `apple banana orange kiwi`.

```python bug
s = "apple banana orange kiwi"
count = 0
for word in s:
    if word[0] in "aeiou"
        count += 1
print(count)
```

Expected output (after fixing):

```text
2
```
:::hint
There are **2** errors. Check lines 3, 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`SyntaxError: expected ':' (line 4)`**. That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `for word in s:` | `for word in s.split():` | Looping over a string gives **characters**, not words. Use `s.split()`. |
| 4 | `    if word[0] in "aeiou"` | `    if word[0] in "aeiou":` | Missing colon (SyntaxError). |
:::fixed
```python
s = "apple banana orange kiwi"
count = 0
for word in s.split():
    if word[0] in "aeiou":
        count += 1
print(count)
```
:::end

:::problem hard | Replace characters | 1 error
**Task:** Replace every space with `_`: `snake_case_name`.

```python bug
s = "snake case name"
s.replace("_", " ")
print(s)
```

Expected output (after fixing):

```text
snake_case_name
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
snake case name
```

instead of

```text
snake_case_name
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `s.replace("_", " ")` | `s = s.replace(" ", "_")` | Two errors: the arguments are in the wrong order (`replace(old, new)`), and the result isn't **stored**, because strings never change in place. |
:::fixed
```python
s = "snake case name"
s = s.replace(" ", "_")
print(s)
```
:::end

:::problem hard | Character frequency | 1 error
**Task:** Print the count of each letter in `aab`: `{'a': 2, 'b': 1}`.

```python bug
s = "aab"
freq = {}
for ch in s:
    freq[ch] += 1
print(freq)
```

Expected output (after fixing):

```text
{'a': 2, 'b': 1}
```
:::hint
There is **1** error. Check line 4.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`KeyError: 'a' (line 4)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 4 | `    freq[ch] += 1` | `    freq[ch] = freq.get(ch, 0) + 1` | The first time a letter appears it's **not in the dict yet** (KeyError). Use `freq.get(ch, 0) + 1`. |
:::fixed
```python
s = "aab"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)
```
:::end
