# 🎁 Surprise · Lists & tuples

List and tuple programs: searching, filtering, transforming and combining sequences.

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Second largest | Exam practice
Write `second_largest(nums)` returning the second largest **distinct** value, or None. `second_largest([4, 9, 9, 2])` → 4.
:::starter
```python norun
def second_largest(nums):
    # write your code here
    pass

print(second_largest([4, 9, 9, 2]))   # 4
```
:::tests
```python norun
assert second_largest([4, 9, 9, 2]) == 4
assert second_largest([5, 5]) is None
assert second_largest([-1, -5]) == -5
```
:::solution
```python
def second_largest(nums):
    unique = sorted(set(nums))
    return unique[-2] if len(unique) >= 2 else None

print(second_largest([4, 9, 9, 2]))   # 4
```
:::explain
`set` removes duplicates, `sorted` orders them, and `[-2]` is the second from the end.
:::end

:::program basic | Remove duplicates, keep order | Exam practice
Write `dedupe(items)`. `dedupe([3, 1, 3, 2, 1])` → `[3, 1, 2]`.
:::starter
```python norun
def dedupe(items):
    # write your code here
    pass

print(dedupe([3, 1, 3, 2, 1]))   # [3, 1, 2]
```
:::tests
```python norun
assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
assert dedupe([]) == []
assert dedupe(["a", "b", "a"]) == ["a", "b"]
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

print(dedupe([3, 1, 3, 2, 1]))   # [3, 1, 2]
```
:::explain
A set gives fast `in` checks, and the list keeps the order of first appearance.
:::end

:::program basic | Rotate left | Exam practice
Write `rotate(nums, k)` returning a new list rotated left by k. `rotate([1, 2, 3, 4, 5], 2)` → `[3, 4, 5, 1, 2]`.
:::starter
```python norun
def rotate(nums, k):
    # write your code here
    pass

print(rotate([1, 2, 3, 4, 5], 2))   # [3, 4, 5, 1, 2]
```
:::tests
```python norun
assert rotate([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
assert rotate([1, 2, 3], 4) == [2, 3, 1]
assert rotate([], 3) == []
```
:::solution
```python
def rotate(nums, k):
    if not nums:
        return []
    k %= len(nums)
    return nums[k:] + nums[:k]

print(rotate([1, 2, 3, 4, 5], 2))   # [3, 4, 5, 1, 2]
```
:::explain
Slicing: the part from k on, followed by the first k. `k %= len` handles k bigger than the list.
:::end

:::program basic | Running total | Exam practice
Write `running_total(nums)`. `running_total([1, 2, 3, 4])` → `[1, 3, 6, 10]`.
:::starter
```python norun
def running_total(nums):
    # write your code here
    pass

print(running_total([1, 2, 3, 4]))   # [1, 3, 6, 10]
```
:::tests
```python norun
assert running_total([1, 2, 3, 4]) == [1, 3, 6, 10]
assert running_total([]) == []
assert running_total([5, -5]) == [5, 0]
```
:::solution
```python
def running_total(nums):
    out = []
    total = 0
    for n in nums:
        total += n
        out.append(total)
    return out

print(running_total([1, 2, 3, 4]))   # [1, 3, 6, 10]
```
:::explain
Carry one total across the loop and record it after every addition.
:::end

:::program medium | Merge two sorted lists | Exam practice
Write `merge(a, b)` merging two sorted lists **without** `sort`. `merge([1, 4, 7], [2, 3, 8])` → `[1, 2, 3, 4, 7, 8]`.
:::starter
```python norun
def merge(a, b):
    # write your code here
    pass

print(merge([1, 4, 7], [2, 3, 8]))   # [1, 2, 3, 4, 7, 8]
```
:::tests
```python norun
assert merge([1, 4, 7], [2, 3, 8]) == [1, 2, 3, 4, 7, 8]
assert merge([], [1, 2]) == [1, 2]
assert merge([1, 1], [1]) == [1, 1, 1]
```
:::solution
```python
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
```
:::explain
Two pointers: always take the smaller front element. When one list runs out, append the rest of the other.
:::end

:::program medium | Matrix transpose | Exam practice
Write `transpose(m)` for a list of lists. `transpose([[1, 2, 3], [4, 5, 6]])` → `[[1, 4], [2, 5], [3, 6]]`.
:::starter
```python norun
def transpose(m):
    # write your code here
    pass

print(transpose([[1, 2, 3], [4, 5, 6]]))   # [[1, 4], [2, 5], [3, 6]]
```
:::tests
```python norun
assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert transpose([[7]]) == [[7]]
```
:::solution
```python
def transpose(m):
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]

print(transpose([[1, 2, 3], [4, 5, 6]]))   # [[1, 4], [2, 5], [3, 6]]
```
:::explain
Column c of the original becomes row c of the result. A nested comprehension builds it (or `list(map(list, zip(*m)))`).
:::end

:::program medium | Sort tuples by the second value | Exam practice
Write `sort_by_price(items)` returning `(name, price)` tuples sorted by price, highest first. Ties keep their order.
:::starter
```python norun
def sort_by_price(items):
    # write your code here
    pass

print(sort_by_price([("pen", 10), ("bag", 50), ("ink", 10)]))   # [('bag', 50), ('pen', 10), ('ink', 10)]
```
:::tests
```python norun
assert sort_by_price([("pen", 10), ("bag", 50), ("ink", 10)]) == [("bag", 50), ("pen", 10), ("ink", 10)]
assert sort_by_price([]) == []
```
:::solution
```python
def sort_by_price(items):
    return sorted(items, key=lambda t: t[1], reverse=True)

print(sort_by_price([("pen", 10), ("bag", 50), ("ink", 10)]))   # [('bag', 50), ('pen', 10), ('ink', 10)]
```
:::explain
`key=lambda t: t[1]` sorts by the second element, and Python's sort is **stable**, so equal prices keep their order.
:::end

:::program medium | Pairs that sum to a target | Exam practice
Write `pairs_with_sum(nums, target)` returning all index pairs `(i, j)` with i < j and `nums[i] + nums[j] == target`.
:::starter
```python norun
def pairs_with_sum(nums, target):
    # write your code here
    pass

print(pairs_with_sum([2, 7, 4, 5, 3], 9))   # [(0, 1), (2, 3)]
```
:::tests
```python norun
assert pairs_with_sum([2, 7, 4, 5, 3], 9) == [(0, 1), (2, 3)]
assert pairs_with_sum([1, 1, 1], 2) == [(0, 1), (0, 2), (1, 2)]
assert pairs_with_sum([], 5) == []
```
:::solution
```python
def pairs_with_sum(nums, target):
    out = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                out.append((i, j))
    return out

print(pairs_with_sum([2, 7, 4, 5, 3], 9))   # [(0, 1), (2, 3)]
```
:::explain
The inner loop starts at `i + 1`, so each pair is checked once and an element is never paired with itself.
:::end

:::program hard | Flatten one level | Exam practice
Write `flatten(nested)` turning a list of lists into one list. `flatten([[1, 2], [3], [], [4, 5]])` → `[1, 2, 3, 4, 5]`.
:::starter
```python norun
def flatten(nested):
    # write your code here
    pass

print(flatten([[1, 2], [3], [], [4, 5]]))   # [1, 2, 3, 4, 5]
```
:::tests
```python norun
assert flatten([[1, 2], [3], [], [4, 5]]) == [1, 2, 3, 4, 5]
assert flatten([]) == []
```
:::solution
```python
def flatten(nested):
    out = []
    for sub in nested:
        out.extend(sub)
    return out

print(flatten([[1, 2], [3], [], [4, 5]]))   # [1, 2, 3, 4, 5]
```
:::explain
`extend` adds every element of `sub`. `append` would add the whole sublist as one item.
:::end

:::program hard | Chunk a list | Exam practice
Write `chunks(items, size)`. `chunks([1, 2, 3, 4, 5], 2)` → `[[1, 2], [3, 4], [5]]`.
:::starter
```python norun
def chunks(items, size):
    # write your code here
    pass

print(chunks([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]
```
:::tests
```python norun
assert chunks([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
assert chunks([], 3) == []
assert chunks([1, 2, 3], 5) == [[1, 2, 3]]
```
:::solution
```python
def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]

print(chunks([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]
```
:::explain
`range(0, len, size)` jumps to the start of each chunk, and slicing past the end is safe, so the last chunk may be shorter.
:::end
