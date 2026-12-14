SLUG = "prep-surprise-sets"
TITLE = "Sets"
INTRO = "Programs with sets: removing duplicates, fast membership tests, and the set operations union `|`, intersection `&`, difference `-` and symmetric difference `^`."

PROGS = [
S("Count distinct values", "basic", "Write `distinct_count(items)`.",
  """
def distinct_count(items):
    return len(set(items))

print(distinct_count([1, 2, 2, 3, 3, 3]))   # 3
""", """
assert distinct_count([1, 2, 2, 3, 3, 3]) == 3
assert distinct_count([]) == 0 and distinct_count("banana") == 3
""", "A set keeps one copy of each value, so its length is the number of distinct values."),

S("Common elements", "basic", "Write `common(a, b)` returning the sorted list of values found in both lists.",
  """
def common(a, b):
    return sorted(set(a) & set(b))

print(common([4, 2, 7, 2, 9], [9, 1, 4, 4, 8]))   # [4, 9]
""", """
assert common([4, 2, 7, 2, 9], [9, 1, 4, 4, 8]) == [4, 9]
assert common([1, 2], [3]) == []
""", "`&` is the intersection. Converting to sets also removes duplicates."),

S("Has duplicates?", "basic", "Write `has_duplicates(items)` returning True if any value appears twice.",
  """
def has_duplicates(items):
    return len(set(items)) != len(items)

print(has_duplicates([1, 2, 3, 1]), has_duplicates([1, 2, 3]))   # True False
""", """
assert has_duplicates([1, 2, 3, 1]) is True
assert has_duplicates([1, 2, 3]) is False and has_duplicates([]) is False
""", "If the set is smaller than the list, some value appeared more than once."),

S("Unique letters", "basic", "Write `unique_letters(word)` returning the sorted list of distinct letters, ignoring case.",
  """
def unique_letters(word):
    return sorted(set(word.lower()))

print(unique_letters("Banana"))   # ['a', 'b', 'n']
""", """
assert unique_letters("Banana") == ["a", "b", "n"]
assert unique_letters("") == []
""", "`set` of a string gives its characters, and `sorted` turns the unordered set into a sorted list."),

S("Club membership", "medium", "Write `club_report(chess, music)` returning `(both, only_chess, either)` as sorted lists.",
  """
def club_report(chess, music):
    c, m = set(chess), set(music)
    return sorted(c & m), sorted(c - m), sorted(c | m)

print(club_report(["Ada", "Bob"], ["Bob", "Cy"]))   # (['Bob'], ['Ada'], ['Ada', 'Bob', 'Cy'])
""", """
assert club_report(["Ada", "Bob"], ["Bob", "Cy"]) == (["Bob"], ["Ada"], ["Ada", "Bob", "Cy"])
assert club_report([], ["x"]) == ([], [], ["x"])
""", "Intersection `&` (both), difference `-` (only the first), union `|` (either)."),

S("In exactly one list", "medium", "Write `exactly_one(a, b)` returning the sorted values that appear in exactly one of the lists.",
  """
def exactly_one(a, b):
    return sorted(set(a) ^ set(b))

print(exactly_one([1, 2, 3], [2, 3, 4]))   # [1, 4]
""", """
assert exactly_one([1, 2, 3], [2, 3, 4]) == [1, 4]
assert exactly_one([1], [1]) == []
""", "The symmetric difference `^` keeps the values in one set or the other but not both."),

S("Missing numbers", "medium", "Write `missing(nums, n)` returning the sorted numbers from 1 to n that are not in `nums`.",
  """
def missing(nums, n):
    return sorted(set(range(1, n + 1)) - set(nums))

print(missing([4, 3, 2, 7, 8, 2, 3, 1], 8))   # [5, 6]
""", """
assert missing([4, 3, 2, 7, 8, 2, 3, 1], 8) == [5, 6]
assert missing([1, 2, 3], 3) == []
""", "Build the set of everything that should be there, then subtract what is there."),

S("Is it a pangram?", "medium", "Write `is_pangram(s)`: True if the sentence uses every letter a–z at least once.",
  """
import string

def is_pangram(s):
    return set(string.ascii_lowercase) <= set(s.lower())

print(is_pangram("The quick brown fox jumps over the lazy dog"))   # True
""", """
assert is_pangram("The quick brown fox jumps over the lazy dog") is True
assert is_pangram("Hello world") is False
""", "`a <= b` on sets means **a is a subset of b**: every letter of the alphabet appears in the sentence."),

S("Remove duplicates, keep order", "hard", "Write `dedupe(items)` keeping the first occurrence of each value, in order.",
  """
def dedupe(items):
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

print(dedupe(["b", "a", "b", "c", "a"]))   # ['b', 'a', 'c']
""", """
assert dedupe(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]
assert dedupe([]) == []
""", "A set alone would lose the order, so use it only for the fast `in` check and keep the order in a list."),

S("Friends in common", "hard", "`friends` maps each person to a set of friends. Write `mutual(friends, a, b)` returning the sorted mutual friends, and `suggest(friends, a)` returning friends-of-friends who aren't already a's friends (sorted, excluding a).",
  """
def mutual(friends, a, b):
    return sorted(friends[a] & friends[b])

def suggest(friends, a):
    result = set()
    for f in friends[a]:
        result |= friends[f]
    return sorted(result - friends[a] - {a})

fr = {"ada": {"bob", "cy"}, "bob": {"ada", "dan"}, "cy": {"ada", "dan", "eve"}, "dan": {"bob", "cy"}, "eve": {"cy"}}
print(mutual(fr, "bob", "cy"), suggest(fr, "ada"))   # ['ada', 'dan'] ['dan', 'eve']
""", """
fr = {"ada": {"bob", "cy"}, "bob": {"ada", "dan"}, "cy": {"ada", "dan", "eve"}, "dan": {"bob", "cy"}, "eve": {"cy"}}
assert mutual(fr, "bob", "cy") == ["ada", "dan"]
assert suggest(fr, "ada") == ["dan", "eve"]
assert suggest(fr, "eve") == ["ada", "dan"]
""", "Intersection gives the mutual friends. For suggestions, union all the friends' friend sets (`|=`), then subtract the existing friends and the person themself."),
]
