# 🎁 Surprise · Sets

Programs with sets: removing duplicates, fast membership tests, and the set operations union `|`, intersection `&`, difference `-` and symmetric difference `^`.

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Count distinct values | Exam practice
Write `distinct_count(items)`.
:::starter
```python norun
def distinct_count(items):
    # write your code here
    pass

print(distinct_count([1, 2, 2, 3, 3, 3]))   # 3
```
:::tests
```python norun
assert distinct_count([1, 2, 2, 3, 3, 3]) == 3
assert distinct_count([]) == 0 and distinct_count("banana") == 3
```
:::solution
```python
def distinct_count(items):
    return len(set(items))

print(distinct_count([1, 2, 2, 3, 3, 3]))   # 3
```
:::explain
A set keeps one copy of each value, so its length is the number of distinct values.
:::end

:::program basic | Common elements | Exam practice
Write `common(a, b)` returning the sorted list of values found in both lists.
:::starter
```python norun
def common(a, b):
    # write your code here
    pass

print(common([4, 2, 7, 2, 9], [9, 1, 4, 4, 8]))   # [4, 9]
```
:::tests
```python norun
assert common([4, 2, 7, 2, 9], [9, 1, 4, 4, 8]) == [4, 9]
assert common([1, 2], [3]) == []
```
:::solution
```python
def common(a, b):
    return sorted(set(a) & set(b))

print(common([4, 2, 7, 2, 9], [9, 1, 4, 4, 8]))   # [4, 9]
```
:::explain
`&` is the intersection. Converting to sets also removes duplicates.
:::end

:::program basic | Has duplicates? | Exam practice
Write `has_duplicates(items)` returning True if any value appears twice.
:::starter
```python norun
def has_duplicates(items):
    # write your code here
    pass

print(has_duplicates([1, 2, 3, 1]), has_duplicates([1, 2, 3]))   # True False
```
:::tests
```python norun
assert has_duplicates([1, 2, 3, 1]) is True
assert has_duplicates([1, 2, 3]) is False and has_duplicates([]) is False
```
:::solution
```python
def has_duplicates(items):
    return len(set(items)) != len(items)

print(has_duplicates([1, 2, 3, 1]), has_duplicates([1, 2, 3]))   # True False
```
:::explain
If the set is smaller than the list, some value appeared more than once.
:::end

:::program basic | Unique letters | Exam practice
Write `unique_letters(word)` returning the sorted list of distinct letters, ignoring case.
:::starter
```python norun
def unique_letters(word):
    # write your code here
    pass

print(unique_letters("Banana"))   # ['a', 'b', 'n']
```
:::tests
```python norun
assert unique_letters("Banana") == ["a", "b", "n"]
assert unique_letters("") == []
```
:::solution
```python
def unique_letters(word):
    return sorted(set(word.lower()))

print(unique_letters("Banana"))   # ['a', 'b', 'n']
```
:::explain
`set` of a string gives its characters, and `sorted` turns the unordered set into a sorted list.
:::end

:::program medium | Club membership | Exam practice
Write `club_report(chess, music)` returning `(both, only_chess, either)` as sorted lists.
:::starter
```python norun
def club_report(chess, music):
    # write your code here
    pass

print(club_report(["Ada", "Bob"], ["Bob", "Cy"]))   # (['Bob'], ['Ada'], ['Ada', 'Bob', 'Cy'])
```
:::tests
```python norun
assert club_report(["Ada", "Bob"], ["Bob", "Cy"]) == (["Bob"], ["Ada"], ["Ada", "Bob", "Cy"])
assert club_report([], ["x"]) == ([], [], ["x"])
```
:::solution
```python
def club_report(chess, music):
    c, m = set(chess), set(music)
    return sorted(c & m), sorted(c - m), sorted(c | m)

print(club_report(["Ada", "Bob"], ["Bob", "Cy"]))   # (['Bob'], ['Ada'], ['Ada', 'Bob', 'Cy'])
```
:::explain
Intersection `&` (both), difference `-` (only the first), union `|` (either).
:::end

:::program medium | In exactly one list | Exam practice
Write `exactly_one(a, b)` returning the sorted values that appear in exactly one of the lists.
:::starter
```python norun
def exactly_one(a, b):
    # write your code here
    pass

print(exactly_one([1, 2, 3], [2, 3, 4]))   # [1, 4]
```
:::tests
```python norun
assert exactly_one([1, 2, 3], [2, 3, 4]) == [1, 4]
assert exactly_one([1], [1]) == []
```
:::solution
```python
def exactly_one(a, b):
    return sorted(set(a) ^ set(b))

print(exactly_one([1, 2, 3], [2, 3, 4]))   # [1, 4]
```
:::explain
The symmetric difference `^` keeps the values in one set or the other but not both.
:::end

:::program medium | Missing numbers | Exam practice
Write `missing(nums, n)` returning the sorted numbers from 1 to n that are not in `nums`.
:::starter
```python norun
def missing(nums, n):
    # write your code here
    pass

print(missing([4, 3, 2, 7, 8, 2, 3, 1], 8))   # [5, 6]
```
:::tests
```python norun
assert missing([4, 3, 2, 7, 8, 2, 3, 1], 8) == [5, 6]
assert missing([1, 2, 3], 3) == []
```
:::solution
```python
def missing(nums, n):
    return sorted(set(range(1, n + 1)) - set(nums))

print(missing([4, 3, 2, 7, 8, 2, 3, 1], 8))   # [5, 6]
```
:::explain
Build the set of everything that should be there, then subtract what is there.
:::end

:::program medium | Is it a pangram? | Exam practice
Write `is_pangram(s)`: True if the sentence uses every letter a–z at least once.
:::starter
```python norun
import string
def is_pangram(s):
    # write your code here
    pass

print(is_pangram("The quick brown fox jumps over the lazy dog"))   # True
```
:::tests
```python norun
assert is_pangram("The quick brown fox jumps over the lazy dog") is True
assert is_pangram("Hello world") is False
```
:::solution
```python
import string

def is_pangram(s):
    return set(string.ascii_lowercase) <= set(s.lower())

print(is_pangram("The quick brown fox jumps over the lazy dog"))   # True
```
:::explain
`a <= b` on sets means **a is a subset of b**: every letter of the alphabet appears in the sentence.
:::end

:::program hard | Remove duplicates, keep order | Exam practice
Write `dedupe(items)` keeping the first occurrence of each value, in order.
:::starter
```python norun
def dedupe(items):
    # write your code here
    pass

print(dedupe(["b", "a", "b", "c", "a"]))   # ['b', 'a', 'c']
```
:::tests
```python norun
assert dedupe(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]
assert dedupe([]) == []
```
:::solution
```python
def dedupe(items):
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

print(dedupe(["b", "a", "b", "c", "a"]))   # ['b', 'a', 'c']
```
:::explain
A set alone would lose the order, so use it only for the fast `in` check and keep the order in a list.
:::end

:::program hard | Friends in common | Exam practice
`friends` maps each person to a set of friends. Write `mutual(friends, a, b)` returning the sorted mutual friends, and `suggest(friends, a)` returning friends-of-friends who aren't already a's friends (sorted, excluding a).
:::starter
```python norun
def mutual(friends, a, b):
    # write your code here
    pass

def suggest(friends, a):
    # write your code here
    pass

print(mutual(fr, "bob", "cy"), suggest(fr, "ada"))   # ['ada', 'dan'] ['dan', 'eve']
```
:::tests
```python norun
fr = {"ada": {"bob", "cy"}, "bob": {"ada", "dan"}, "cy": {"ada", "dan", "eve"}, "dan": {"bob", "cy"}, "eve": {"cy"}}
assert mutual(fr, "bob", "cy") == ["ada", "dan"]
assert suggest(fr, "ada") == ["dan", "eve"]
assert suggest(fr, "eve") == ["ada", "dan"]
```
:::solution
```python
def mutual(friends, a, b):
    return sorted(friends[a] & friends[b])

def suggest(friends, a):
    result = set()
    for f in friends[a]:
        result |= friends[f]
    return sorted(result - friends[a] - {a})

fr = {"ada": {"bob", "cy"}, "bob": {"ada", "dan"}, "cy": {"ada", "dan", "eve"}, "dan": {"bob", "cy"}, "eve": {"cy"}}
print(mutual(fr, "bob", "cy"), suggest(fr, "ada"))   # ['ada', 'dan'] ['dan', 'eve']
```
:::explain
Intersection gives the mutual friends. For suggestions, union all the friends' friend sets (`|=`), then subtract the existing friends and the person themself.
:::end
