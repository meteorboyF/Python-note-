# 🎁 Surprise · CSP programs

Programs around constraint satisfaction: consistency checks, backtracking, forward checking, MRV, LCV and AC-3, building up to a full solver.

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Is an assignment consistent? | Exam practice
`neighbors` maps region → list of neighbours. Write `consistent(assignment, neighbors)` returning True if no two neighbours share a colour (unassigned regions are ignored).
:::starter
```python norun
def consistent(assignment, neighbors):
    # write your code here
    pass

print(consistent({"A": "R", "B": "G"}, nb), consistent({"A": "R", "C": "R"}, nb))   # True False
```
:::tests
```python norun
nb = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
assert consistent({"A": "R", "B": "G"}, nb) is True
assert consistent({"A": "R", "C": "R"}, nb) is False
assert consistent({}, nb) is True
```
:::solution
```python
def consistent(assignment, neighbors):
    for v, color in assignment.items():
        for n in neighbors[v]:
            if n in assignment and assignment[n] == color:
                return False
    return True

nb = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
print(consistent({"A": "R", "B": "G"}, nb), consistent({"A": "R", "C": "R"}, nb))   # True False
```
:::explain
Check every assigned variable against its assigned neighbours. One clash is enough to return False.
:::end

:::program basic | Is a value safe? | Exam practice
Write `can_assign(var, value, assignment, neighbors)` returning True if giving `var` this colour doesn't clash with an assigned neighbour.
:::starter
```python norun
def can_assign(var, value, assignment, neighbors):
    # write your code here
    pass

print(can_assign("B", "R", {"A": "R"}, nb), can_assign("B", "G", {"A": "R"}, nb))   # False True
```
:::tests
```python norun
nb = {"A": ["B"], "B": ["A"]}
assert can_assign("B", "R", {"A": "R"}, nb) is False
assert can_assign("B", "G", {"A": "R"}, nb) is True
assert can_assign("A", "R", {}, nb) is True
```
:::solution
```python
def can_assign(var, value, assignment, neighbors):
    return all(assignment.get(n) != value for n in neighbors[var])

nb = {"A": ["B"], "B": ["A"]}
print(can_assign("B", "R", {"A": "R"}, nb), can_assign("B", "G", {"A": "R"}, nb))   # False True
```
:::explain
This is the `if value is consistent with assignment` line of the backtracking pseudocode. `get` returns None for unassigned neighbours.
:::end

:::program basic | Count constraint violations | Exam practice
Write `violations(assignment, edges)` returning how many edges (a, b) have both ends assigned the same colour.
:::starter
```python norun
def violations(assignment, edges):
    # write your code here
    pass

print(violations({"A": "R", "B": "R", "C": "G"}, [("A", "B"), ("B", "C"), ("A", "C")]))   # 1
```
:::tests
```python norun
assert violations({"A": "R", "B": "R", "C": "G"}, [("A", "B"), ("B", "C"), ("A", "C")]) == 1
assert violations({"A": "R", "B": "R", "C": "R"}, [("A", "B"), ("B", "C"), ("A", "C")]) == 3
assert violations({}, [("A", "B")]) == 0
```
:::solution
```python
def violations(assignment, edges):
    return sum(1 for a, b in edges if a in assignment and b in assignment and assignment[a] == assignment[b])

print(violations({"A": "R", "B": "R", "C": "G"}, [("A", "B"), ("B", "C"), ("A", "C")]))   # 1
```
:::explain
Each edge is a constraint, so count the ones broken. (Local-search CSP solvers try to minimise this number.)
:::end

:::program medium | Backtracking map colouring | Exam practice
Write `color_map(variables, colors, neighbors)` using plain backtracking (given orders). Return the solution dict, or None.
:::starter
```python norun
def color_map(variables, colors, neighbors):
    # write your code here
    pass

print(color_map(["WA", "NT", "SA", "Q", "NSW", "V", "T"], ["R", "G", "B"], nb))
```
:::tests
```python norun
nb = {"WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"], "Q": ["NT", "SA", "NSW"],
      "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": []}
sol = color_map(["WA", "NT", "SA", "Q", "NSW", "V", "T"], ["R", "G", "B"], nb)
assert sol is not None and len(sol) == 7
assert all(sol[a] != sol[b] for a in nb for b in nb[a])
tri = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]}
assert color_map(["A", "B", "C"], ["R", "G"], tri) is None
```
:::solution
```python
def color_map(variables, colors, neighbors):
    def backtrack(assignment):
        if len(assignment) == len(variables):
            return dict(assignment)
        var = next(v for v in variables if v not in assignment)
        for c in colors:
            if all(assignment.get(n) != c for n in neighbors[var]):
                assignment[var] = c
                result = backtrack(assignment)
                if result:
                    return result
                del assignment[var]
        return None
    return backtrack({})

nb = {"WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"], "Q": ["NT", "SA", "NSW"],
      "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": []}
print(color_map(["WA", "NT", "SA", "Q", "NSW", "V", "T"], ["R", "G", "B"], nb))
```
:::explain
This is the backtracking pseudocode in Python: a base case, pick the next variable, try each consistent value, recurse, and **undo** (`del`) when the recursion fails.
:::end

:::program medium | N-Queens with backtracking | Exam practice
Write `n_queens(n)` returning one solution as a list where index = column and value = row (0-based), or None.
:::starter
```python norun
def n_queens(n):
    # write your code here
    pass

print(n_queens(4))   # [1, 3, 0, 2]
```
:::tests
```python norun
assert n_queens(4) == [1, 3, 0, 2]
assert n_queens(1) == [0]
assert n_queens(3) is None and n_queens(2) is None
s = n_queens(8)
assert len(s) == 8 and len(set(s)) == 8 and all(abs(s[i] - s[j]) != j - i for i in range(8) for j in range(i + 1, 8))
```
:::solution
```python
def n_queens(n):
    rows = []
    def safe(r):
        c = len(rows)
        return all(r != r2 and abs(r - r2) != c - c2 for c2, r2 in enumerate(rows))
    def place():
        if len(rows) == n:
            return True
        for r in range(n):
            if safe(r):
                rows.append(r)
                if place():
                    return True
                rows.pop()
        return False
    return rows if place() else None

print(n_queens(4))   # [1, 3, 0, 2]
```
:::explain
Variables are the columns and values are the rows. `safe` checks the row and diagonal constraints against every queen already placed, and `pop()` is the undo.
:::end

:::program medium | Forward checking step | Exam practice
Write `forward_check(var, value, domains, neighbors, assignment)` returning a **new** domains dict with `value` removed from every unassigned neighbour, or None if a domain becomes empty.
:::starter
```python norun
def forward_check(var, value, domains, neighbors, assignment):
    # write your code here
    pass

print(forward_check("A", "G", doms, nb, {}), forward_check("A", "R", doms, nb, {}))
```
:::tests
```python norun
doms = {"A": ["R", "G"], "B": ["R", "G"], "C": ["R"]}
nb = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
assert forward_check("A", "G", doms, nb, {}) == {"A": ["G"], "B": ["R"], "C": ["R"]}
assert forward_check("A", "R", doms, nb, {}) is None
assert doms == {"A": ["R", "G"], "B": ["R", "G"], "C": ["R"]}
```
:::solution
```python
def forward_check(var, value, domains, neighbors, assignment):
    new = {v: list(d) for v, d in domains.items()}
    new[var] = [value]
    for n in neighbors[var]:
        if n not in assignment:
            new[n] = [x for x in new[n] if x != value]
            if not new[n]:
                return None
    return new

doms = {"A": ["R", "G"], "B": ["R", "G"], "C": ["R"]}
nb = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
print(forward_check("A", "G", doms, nb, {}), forward_check("A", "R", doms, nb, {}))
```
:::explain
Copy the domains so that backtracking can restore the old ones, then cross the chosen colour off each unassigned neighbour. An empty domain means this choice is a dead end.
:::end

:::program medium | MRV variable selection | Exam practice
Write `select_mrv(domains, assignment, neighbors)`: the unassigned variable with the fewest values; ties → most unassigned neighbours (degree); then alphabetical.
:::starter
```python norun
def select_mrv(domains, assignment, neighbors):
    # write your code here
    pass

print(select_mrv(doms, {}, nb))   # B
```
:::tests
```python norun
doms = {"A": ["R", "G"], "B": ["R", "G"], "C": ["R", "G", "B"]}
nb = {"A": ["C"], "B": ["A", "C"], "C": ["A", "B"]}
assert select_mrv(doms, {}, nb) == "B"
assert select_mrv(doms, {"B": "R"}, nb) == "A"
assert select_mrv({"X": [1], "Y": [1, 2]}, {}, {"X": [], "Y": []}) == "X"
```
:::solution
```python
def select_mrv(domains, assignment, neighbors):
    unassigned = [v for v in domains if v not in assignment]
    degree = lambda v: sum(1 for n in neighbors[v] if n not in assignment)
    return min(unassigned, key=lambda v: (len(domains[v]), -degree(v), v))

doms = {"A": ["R", "G"], "B": ["R", "G"], "C": ["R", "G", "B"]}
nb = {"A": ["C"], "B": ["A", "C"], "C": ["A", "B"]}
print(select_mrv(doms, {}, nb))   # B
```
:::explain
`min` with a tuple key compares the first item (domain size), then the second (negative degree, so a bigger degree wins), then the name.
:::end

:::program hard | LCV value ordering | Exam practice
Write `order_lcv(var, domains, assignment, neighbors)` returning var's values sorted by how many values they rule out in unassigned neighbours' domains (fewest first; ties keep domain order).
:::starter
```python norun
def order_lcv(var, domains, assignment, neighbors):
    # write your code here
    pass

print(order_lcv("A", doms, {}, nb))   # ['B', 'G', 'R']
```
:::tests
```python norun
doms = {"A": ["R", "G", "B"], "B": ["R", "G"], "C": ["R"]}
nb = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
assert order_lcv("A", doms, {}, nb) == ["B", "G", "R"]
assert order_lcv("A", doms, {"C": "R"}, nb) == ["B", "R", "G"]
```
:::solution
```python
def order_lcv(var, domains, assignment, neighbors):
    def ruled_out(value):
        return sum(1 for n in neighbors[var] if n not in assignment for x in domains[n] if x == value)
    return sorted(domains[var], key=ruled_out)

doms = {"A": ["R", "G", "B"], "B": ["R", "G"], "C": ["R"]}
nb = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
print(order_lcv("A", doms, {}, nb))   # ['B', 'G', 'R']
```
:::explain
For map colouring, choosing colour x removes x from each unassigned neighbour that still has it. `sorted` is stable, so equal counts keep their original order.
:::end

:::program hard | AC-3 | Exam practice
Write `ac3(domains, neighbors, ok)` where `ok(a, b, x, y)` says whether A = x and B = y are compatible. Make every arc consistent **in place** and return False if a domain empties.
:::starter
```python norun
from collections import deque
def ac3(domains, neighbors, ok):
    # write your code here
    pass

print(ac3(doms, nb, less), doms)   # True {'X': [1], 'Y': [2], 'Z': [3]}
```
:::tests
```python norun
doms = {"X": [1, 2, 3], "Y": [1, 2, 3], "Z": [1, 2, 3]}
nb = {"X": ["Y"], "Y": ["X", "Z"], "Z": ["Y"]}
less = lambda a, b, x, y: x < y if (a, b) in (("X", "Y"), ("Y", "Z")) else x > y
assert ac3(doms, nb, less) is True and doms == {"X": [1], "Y": [2], "Z": [3]}
d2 = {"A": ["R"], "B": ["R"]}
assert ac3(d2, {"A": ["B"], "B": ["A"]}, lambda a, b, x, y: x != y) is False
```
:::solution
```python
from collections import deque

def ac3(domains, neighbors, ok):
    queue = deque((a, b) for a in domains for b in neighbors[a])
    while queue:
        a, b = queue.popleft()
        removed = [x for x in domains[a] if not any(ok(a, b, x, y) for y in domains[b])]
        if removed:
            domains[a] = [x for x in domains[a] if x not in removed]
            if not domains[a]:
                return False
            for c in neighbors[a]:
                if c != b:
                    queue.append((c, a))
    return True

doms = {"X": [1, 2, 3], "Y": [1, 2, 3], "Z": [1, 2, 3]}
nb = {"X": ["Y"], "Y": ["X", "Z"], "Z": ["Y"]}
less = lambda a, b, x, y: x < y if (a, b) in (("X", "Y"), ("Y", "Z")) else x > y
print(ac3(doms, nb, less), doms)   # True {'X': [1], 'Y': [2], 'Z': [3]}
```
:::explain
REVISE removes the values of the first variable that have no support in the second. If a domain changed, re-check every arc pointing into it. This is simulation 7 from the CSP tab.
:::end

:::program hard | Full solver: MRV + forward checking | Exam practice
Write `solve(variables, domains, neighbors)` for map colouring using MRV (ties: degree, then name) and forward checking. Return a solution or None.
:::starter
```python norun
def solve(variables, domains, neighbors):
    # write your code here
    pass

print(solve(V, {v: ["R", "G", "B"] for v in V}, nb))
```
:::tests
```python norun
nb = {"WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"], "Q": ["NT", "SA", "NSW"],
      "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": []}
V = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
sol = solve(V, {v: ["R", "G", "B"] for v in V}, nb)
assert sol is not None and all(sol[a] != sol[b] for a in nb for b in nb[a])
assert sol["SA"] == "R"
tri = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]}
assert solve(["A", "B", "C"], {v: ["R", "G"] for v in "ABC"}, tri) is None
```
:::solution
```python
def solve(variables, domains, neighbors):
    def select(doms, assignment):
        un = [v for v in variables if v not in assignment]
        deg = lambda v: sum(1 for n in neighbors[v] if n not in assignment)
        return min(un, key=lambda v: (len(doms[v]), -deg(v), v))

    def backtrack(assignment, doms):
        if len(assignment) == len(variables):
            return dict(assignment)
        var = select(doms, assignment)
        for value in doms[var]:
            if any(assignment.get(n) == value for n in neighbors[var]):
                continue
            new = {v: list(d) for v, d in doms.items()}
            new[var] = [value]
            ok = True
            for n in neighbors[var]:
                if n not in assignment:
                    new[n] = [x for x in new[n] if x != value]
                    if not new[n]:
                        ok = False
            if ok:
                assignment[var] = value
                result = backtrack(assignment, new)
                if result:
                    return result
                del assignment[var]
        return None

    return backtrack({}, {v: list(domains[v]) for v in variables})

nb = {"WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"], "Q": ["NT", "SA", "NSW"],
      "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": []}
V = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
print(solve(V, {v: ["R", "G", "B"] for v in V}, nb))
```
:::explain
Everything combined: MRV (with degree) picks SA first (degree 5), forward checking prunes the neighbours, and a fresh domain copy at each level makes undoing free. Compare with simulation 5 on the CSP tab.
:::end
