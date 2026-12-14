SLUG = "prep-surprise-lists"
TITLE = "Lists & tuples"
INTRO = "List and tuple programs: searching, filtering, transforming and combining sequences."

PROGS = [
S("Second largest", "basic", "Write `second_largest(nums)` returning the second largest **distinct** value, or None. `second_largest([4, 9, 9, 2])` → 4.",
  """
def second_largest(nums):
    unique = sorted(set(nums))
    return unique[-2] if len(unique) >= 2 else None

print(second_largest([4, 9, 9, 2]))   # 4
""", """
assert second_largest([4, 9, 9, 2]) == 4
assert second_largest([5, 5]) is None
assert second_largest([-1, -5]) == -5
""", "`set` removes duplicates, `sorted` orders them, and `[-2]` is the second from the end."),

S("Remove duplicates, keep order", "basic", "Write `dedupe(items)`. `dedupe([3, 1, 3, 2, 1])` → `[3, 1, 2]`.",
  """
def dedupe(items):
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

print(dedupe([3, 1, 3, 2, 1]))   # [3, 1, 2]
""", """
assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
assert dedupe([]) == []
assert dedupe(["a", "b", "a"]) == ["a", "b"]
""", "A set gives fast `in` checks, and the list keeps the order of first appearance."),

S("Rotate left", "basic", "Write `rotate(nums, k)` returning a new list rotated left by k. `rotate([1, 2, 3, 4, 5], 2)` → `[3, 4, 5, 1, 2]`.",
  """
def rotate(nums, k):
    if not nums:
        return []
    k %= len(nums)
    return nums[k:] + nums[:k]

print(rotate([1, 2, 3, 4, 5], 2))   # [3, 4, 5, 1, 2]
""", """
assert rotate([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
assert rotate([1, 2, 3], 4) == [2, 3, 1]
assert rotate([], 3) == []
""", "Slicing: the part from k on, followed by the first k. `k %= len` handles k bigger than the list."),

S("Running total", "basic", "Write `running_total(nums)`. `running_total([1, 2, 3, 4])` → `[1, 3, 6, 10]`.",
  """
def running_total(nums):
    out = []
    total = 0
    for n in nums:
        total += n
        out.append(total)
    return out

print(running_total([1, 2, 3, 4]))   # [1, 3, 6, 10]
""", """
assert running_total([1, 2, 3, 4]) == [1, 3, 6, 10]
assert running_total([]) == []
assert running_total([5, -5]) == [5, 0]
""", "Carry one total across the loop and record it after every addition."),

S("Merge two sorted lists", "medium", "Write `merge(a, b)` merging two sorted lists **without** `sort`. `merge([1, 4, 7], [2, 3, 8])` → `[1, 2, 3, 4, 7, 8]`.",
  """
def merge(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out + a[i:] + b[j:]

print(merge([1, 4, 7], [2, 3, 8]))   # [1, 2, 3, 4, 7, 8]
""", """
assert merge([1, 4, 7], [2, 3, 8]) == [1, 2, 3, 4, 7, 8]
assert merge([], [1, 2]) == [1, 2]
assert merge([1, 1], [1]) == [1, 1, 1]
""", "Two pointers: always take the smaller front element. When one list runs out, append the rest of the other."),

S("Matrix transpose", "medium", "Write `transpose(m)` for a list of lists. `transpose([[1, 2, 3], [4, 5, 6]])` → `[[1, 4], [2, 5], [3, 6]]`.",
  """
def transpose(m):
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]

print(transpose([[1, 2, 3], [4, 5, 6]]))   # [[1, 4], [2, 5], [3, 6]]
""", """
assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert transpose([[7]]) == [[7]]
""", "Column c of the original becomes row c of the result. A nested comprehension builds it (or `list(map(list, zip(*m)))`)."),

S("Sort tuples by the second value", "medium", "Write `sort_by_price(items)` returning `(name, price)` tuples sorted by price, highest first. Ties keep their order.",
  """
def sort_by_price(items):
    return sorted(items, key=lambda t: t[1], reverse=True)

print(sort_by_price([("pen", 10), ("bag", 50), ("ink", 10)]))   # [('bag', 50), ('pen', 10), ('ink', 10)]
""", """
assert sort_by_price([("pen", 10), ("bag", 50), ("ink", 10)]) == [("bag", 50), ("pen", 10), ("ink", 10)]
assert sort_by_price([]) == []
""", "`key=lambda t: t[1]` sorts by the second element, and Python's sort is **stable**, so equal prices keep their order."),

S("Pairs that sum to a target", "medium", "Write `pairs_with_sum(nums, target)` returning all index pairs `(i, j)` with i < j and `nums[i] + nums[j] == target`.",
  """
def pairs_with_sum(nums, target):
    out = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                out.append((i, j))
    return out

print(pairs_with_sum([2, 7, 4, 5, 3], 9))   # [(0, 1), (2, 3)]
""", """
assert pairs_with_sum([2, 7, 4, 5, 3], 9) == [(0, 1), (2, 3)]
assert pairs_with_sum([1, 1, 1], 2) == [(0, 1), (0, 2), (1, 2)]
assert pairs_with_sum([], 5) == []
""", "The inner loop starts at `i + 1`, so each pair is checked once and an element is never paired with itself."),

S("Flatten one level", "hard", "Write `flatten(nested)` turning a list of lists into one list. `flatten([[1, 2], [3], [], [4, 5]])` → `[1, 2, 3, 4, 5]`.",
  """
def flatten(nested):
    out = []
    for sub in nested:
        out.extend(sub)
    return out

print(flatten([[1, 2], [3], [], [4, 5]]))   # [1, 2, 3, 4, 5]
""", """
assert flatten([[1, 2], [3], [], [4, 5]]) == [1, 2, 3, 4, 5]
assert flatten([]) == []
""", "`extend` adds every element of `sub`. `append` would add the whole sublist as one item."),

S("Chunk a list", "hard", "Write `chunks(items, size)`. `chunks([1, 2, 3, 4, 5], 2)` → `[[1, 2], [3, 4], [5]]`.",
  """
def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]

print(chunks([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]
""", """
assert chunks([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
assert chunks([], 3) == []
assert chunks([1, 2, 3], 5) == [[1, 2, 3]]
""", "`range(0, len, size)` jumps to the start of each chunk, and slicing past the end is safe, so the last chunk may be shorter."),
]
