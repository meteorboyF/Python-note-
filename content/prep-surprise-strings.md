# 🎁 Surprise · Strings

Text-processing programs: counting, reversing, cleaning and checking strings.

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Count vowels and consonants | Exam practice
Write `vowel_consonant(s)` returning `(vowels, consonants)`, counting letters only and ignoring case. `vowel_consonant("Hello World!")` → `(3, 7)`.
:::starter
```python norun
def vowel_consonant(s):
    # write your code here
    pass

print(vowel_consonant("Hello World!"))   # (3, 7)
```
:::tests
```python norun
assert vowel_consonant("Hello World!") == (3, 7)
assert vowel_consonant("") == (0, 0)
assert vowel_consonant("AEIOU xyz 123") == (5, 3)
```
:::solution
```python
def vowel_consonant(s):
    v = c = 0
    for ch in s.lower():
        if ch.isalpha():
            if ch in "aeiou":
                v += 1
            else:
                c += 1
    return v, c

print(vowel_consonant("Hello World!"))   # (3, 7)
```
:::explain
Lowercase once, skip anything that isn't a letter with `isalpha()`, then split vowels from consonants.
:::end

:::program basic | Palindrome sentence | Exam practice
Write `is_palindrome(s)` that ignores case, spaces and punctuation. `is_palindrome("A man, a plan, a canal: Panama")` → True.
:::starter
```python norun
def is_palindrome(s):
    # write your code here
    pass

print(is_palindrome("A man, a plan, a canal: Panama"))   # True
```
:::tests
```python norun
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("race a car") is False
assert is_palindrome("") is True and is_palindrome("Madam") is True
```
:::solution
```python
def is_palindrome(s):
    clean = "".join(ch.lower() for ch in s if ch.isalnum())
    return clean == clean[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))   # True
```
:::explain
Clean first (keep letters and digits, lowercase), then compare with its reverse `[::-1]`.
:::end

:::program basic | Reverse each word | Exam practice
Write `reverse_words(s)` that reverses each word but keeps the word order. `reverse_words("hello world")` → `"olleh dlrow"`.
:::starter
```python norun
def reverse_words(s):
    # write your code here
    pass

print(reverse_words("hello world"))   # olleh dlrow
```
:::tests
```python norun
assert reverse_words("hello world") == "olleh dlrow"
assert reverse_words("a") == "a"
assert reverse_words("Python is fun") == "nohtyP si nuf"
```
:::solution
```python
def reverse_words(s):
    return " ".join(w[::-1] for w in s.split())

print(reverse_words("hello world"))   # olleh dlrow
```
:::explain
`split()` gives the words, each one is reversed by slicing, and `" ".join` glues them back together.
:::end

:::program basic | Character frequency | Exam practice
Write `char_freq(s)` returning a dict of letter → count (letters only, lowercase). `char_freq("Aab!")` → `{'a': 2, 'b': 1}`.
:::starter
```python norun
def char_freq(s):
    # write your code here
    pass

print(char_freq("Aab!"))   # {'a': 2, 'b': 1}
```
:::tests
```python norun
assert char_freq("Aab!") == {"a": 2, "b": 1}
assert char_freq("") == {}
assert char_freq("Mississippi")["s"] == 4
```
:::solution
```python
def char_freq(s):
    freq = {}
    for ch in s.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return freq

print(char_freq("Aab!"))   # {'a': 2, 'b': 1}
```
:::explain
The `get(key, 0) + 1` counting pattern, with `collections.Counter` as the shortcut.
:::end

:::program basic | Capitalise words | Exam practice
Write `title_case(s)` that capitalises the first letter of every word and lowercases the rest, **without** `.title()`. `title_case("hELLO wORLD")` → `"Hello World"`.
:::starter
```python norun
def title_case(s):
    # write your code here
    pass

print(title_case("hELLO wORLD"))   # Hello World
```
:::tests
```python norun
assert title_case("hELLO wORLD") == "Hello World"
assert title_case("python") == "Python"
assert title_case("a b c") == "A B C"
```
:::solution
```python
def title_case(s):
    words = []
    for w in s.split():
        words.append(w[0].upper() + w[1:].lower())
    return " ".join(words)

print(title_case("hELLO wORLD"))   # Hello World
```
:::explain
Build each word from its first character uppercased plus the rest lowercased. Strings are immutable, so you build new ones.
:::end

:::program medium | Anagram check | Exam practice
Write `is_anagram(a, b)` ignoring spaces and case. `is_anagram("Listen", "Silent")` → True.
:::starter
```python norun
def is_anagram(a, b):
    # write your code here
    pass

print(is_anagram("Listen", "Silent"))   # True
```
:::tests
```python norun
assert is_anagram("Listen", "Silent") is True
assert is_anagram("Dormitory", "dirty room") is True
assert is_anagram("abc", "abd") is False
```
:::solution
```python
def is_anagram(a, b):
    clean = lambda s: sorted(s.replace(" ", "").lower())
    return clean(a) == clean(b)

print(is_anagram("Listen", "Silent"))   # True
```
:::explain
Two words are anagrams when they contain the same letters the same number of times. Sorting both gives the same list exactly then.
:::end

:::program medium | Compress a string | Exam practice
Write `compress(s)` for run-length encoding. `compress("aaabccdddd")` → `"a3b1c2d4"`.
:::starter
```python norun
def compress(s):
    # write your code here
    pass

print(compress("aaabccdddd"))   # a3b1c2d4
```
:::tests
```python norun
assert compress("aaabccdddd") == "a3b1c2d4"
assert compress("") == ""
assert compress("a") == "a1"
assert compress("abab") == "a1b1a1b1"
```
:::solution
```python
def compress(s):
    if not s:
        return ""
    out = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            out.append(s[i - 1] + str(count))
            count = 1
    out.append(s[-1] + str(count))
    return "".join(out)

print(compress("aaabccdddd"))   # a3b1c2d4
```
:::explain
Compare each character with the previous one. When the run ends, write `char + count` and reset. Don't forget the **last run** after the loop.
:::end

:::program medium | Longest word | Exam practice
Write `longest_word(s)` returning the longest word (the first one if tied), ignoring punctuation at the ends. `longest_word("I love programming!")` → `"programming"`.
:::starter
```python norun
def longest_word(s):
    # write your code here
    pass

print(longest_word("I love programming!"))   # programming
```
:::tests
```python norun
assert longest_word("I love programming!") == "programming"
assert longest_word("cat dog") == "cat"
assert longest_word("Hi, there.") == "there"
```
:::solution
```python
def longest_word(s):
    words = [w.strip(".,!?;:") for w in s.split()]
    return max(words, key=len)

print(longest_word("I love programming!"))   # programming
```
:::explain
`strip(chars)` removes those characters from both ends. `max(..., key=len)` compares by length and keeps the first of equal ones.
:::end

:::program hard | Caesar cipher | Exam practice
Write `caesar(text, k)` shifting letters by k (keep case, leave other characters). `caesar("Hello, World!", 3)` → `"Khoor, Zruog!"`.
:::starter
```python norun
def caesar(text, k):
    # write your code here
    pass

print(caesar("Hello, World!", 3))   # Khoor, Zruog!
```
:::tests
```python norun
assert caesar("Hello, World!", 3) == "Khoor, Zruog!"
assert caesar("xyz", 3) == "abc"
assert caesar(caesar("Secret", 5), -5) == "Secret"
```
:::solution
```python
def caesar(text, k):
    out = []
    for ch in text:
        if ch.isupper():
            out.append(chr((ord(ch) - 65 + k) % 26 + 65))
        elif ch.islower():
            out.append(chr((ord(ch) - 97 + k) % 26 + 97))
        else:
            out.append(ch)
    return "".join(out)

print(caesar("Hello, World!", 3))   # Khoor, Zruog!
```
:::explain
`ord` gives a character's code (A = 65, a = 97). Shift its position 0–25, wrap with `% 26`, then convert back with `chr`.
:::end

:::program hard | Valid password | Exam practice
Write `valid_password(p)`: at least 8 characters, and at least one uppercase, one lowercase, one digit and one of `!@#$%`.
:::starter
```python norun
def valid_password(p):
    # write your code here
    pass

print(valid_password("Secr3t!x"), valid_password("password"))   # True False
```
:::tests
```python norun
assert valid_password("Secr3t!x") is True
assert valid_password("password") is False
assert valid_password("Sh0rt!") is False
assert valid_password("NOLOWER1!") is False and valid_password("NoSpecial12") is False
```
:::solution
```python
def valid_password(p):
    return (len(p) >= 8
            and any(c.isupper() for c in p)
            and any(c.islower() for c in p)
            and any(c.isdigit() for c in p)
            and any(c in "!@#$%" for c in p))

print(valid_password("Secr3t!x"), valid_password("password"))   # True False
```
:::explain
Each rule is one `any(...)` over the characters, and `and` combines them. Brackets let the expression span several lines.
:::end
