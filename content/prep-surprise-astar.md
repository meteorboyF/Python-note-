# 🎁 Surprise · A* programs

Small programs around A*: heuristics, priority queues, path reconstruction and the full search. They build up to the full Offline 01 solution.

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Euclidean heuristic | Exam practice
`coords` maps node → (x, y). Write `heuristic(node, goal, coords)` returning the straight-line distance.
:::starter
```python norun
import math
def heuristic(node, goal, coords):
    # write your code here
    pass

print(heuristic("S", "G", {"S": (1, 2), "G": (4, 6)}))   # 5.0
```
:::tests
```python norun
c = {"S": (1, 2), "G": (4, 6), "A": (4, 6)}
assert heuristic("S", "G", c) == 5.0
assert heuristic("G", "G", c) == 0
assert heuristic("A", "G", c) == 0
```
:::solution
```python
import math

def heuristic(node, goal, coords):
    x1, y1 = coords[node]
    x2, y2 = coords[goal]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

print(heuristic("S", "G", {"S": (1, 2), "G": (4, 6)}))   # 5.0
```
:::explain
Look up both positions, unpack them, and apply √(dx² + dy²). h(goal) is always 0.
:::end

:::program basic | Manhattan heuristic on a grid | Exam practice
Write `manhattan(cell, goal)` for grid cells given as (row, col).
:::starter
```python norun
def manhattan(cell, goal):
    # write your code here
    pass

print(manhattan((0, 0), (3, 4)))   # 7
```
:::tests
```python norun
assert manhattan((0, 0), (3, 4)) == 7
assert manhattan((5, 5), (5, 5)) == 0
assert manhattan((4, 1), (1, 3)) == 5
```
:::solution
```python
def manhattan(cell, goal):
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

print(manhattan((0, 0), (3, 4)))   # 7
```
:::explain
On a 4-way grid you need at least |Δrow| + |Δcol| moves, so Manhattan distance is admissible there.
:::end

:::program basic | Read the graph input | Exam practice
Write `read_graph(text)` that parses the Offline 01 format and returns `(coords, adjlist, start, goal)` (directed edges).
:::starter
```python norun
def read_graph(text):
    # write your code here
    pass

print(read_graph("3\nS 1 2\nA 2 2\nG 4 5\n3\nS A 1\nA G 1\nS G 10\nS\nG"))
```
:::tests
```python norun
c, adj, s, g = read_graph("3\nS 1 2\nA 2 2\nG 4 5\n3\nS A 1\nA G 1\nS G 10\nS\nG")
assert c == {"S": (1, 2), "A": (2, 2), "G": (4, 5)}
assert adj == {"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}
assert (s, g) == ("S", "G")
```
:::solution
```python
def read_graph(text):
    lines = text.strip().split("\n")
    V = int(lines[0])
    coords, adjlist = {}, {}
    for i in range(1, V + 1):
        nid, x, y = lines[i].split()
        coords[nid] = (int(x), int(y))
        adjlist[nid] = []
    E = int(lines[V + 1])
    for i in range(V + 2, V + 2 + E):
        a, b, c = lines[i].split()
        adjlist[a].append((b, int(c)))
    return coords, adjlist, lines[V + 2 + E].strip(), lines[V + 3 + E].strip()

print(read_graph("3\nS 1 2\nA 2 2\nG 4 5\n3\nS A 1\nA G 1\nS G 10\nS\nG"))
```
:::explain
Line 0 is V, the next V lines are nodes, then E and E edge lines, then the start and goal. Give every node an empty list first, so nodes without outgoing edges still have a key.
:::end

:::program basic | Rebuild the path | Exam practice
Each state is a tuple `(node, parent_state)`. Write `build_path(state)` returning the node list from the start.
:::starter
```python norun
def build_path(state):
    # write your code here
    pass

print(build_path(g))   # ['S', 'A', 'G']
```
:::tests
```python norun
s = ("S", None); a = ("A", s); g = ("G", a)
assert build_path(g) == ["S", "A", "G"]
assert build_path(s) == ["S"]
```
:::solution
```python
def build_path(state):
    path = []
    while state is not None:
        node, parent = state
        path.append(node)
        state = parent
    return path[::-1]

s = ("S", None)
a = ("A", s)
g = ("G", a)
print(build_path(g))   # ['S', 'A', 'G']
```
:::explain
Follow the parent links back to the start (whose parent is None), collecting nodes, then reverse.
:::end

:::program medium | Priority queue of (f, node) | Exam practice
Write `pop_order(items)` that pushes the `(f, node)` pairs into a `heapq` and returns the node names in the order they're popped.
:::starter
```python norun
import heapq
def pop_order(items):
    # write your code here
    pass

print(pop_order([(7, "A"), (4, "C"), (5, "D"), (4, "B")]))   # ['B', 'C', 'D', 'A']
```
:::tests
```python norun
assert pop_order([(7, "A"), (4, "C"), (5, "D"), (4, "B")]) == ["B", "C", "D", "A"]
assert pop_order([]) == []
```
:::solution
```python
import heapq

def pop_order(items):
    heap = []
    for f, node in items:
        heapq.heappush(heap, (f, node))
    out = []
    while heap:
        out.append(heapq.heappop(heap)[1])
    return out

print(pop_order([(7, "A"), (4, "C"), (5, "D"), (4, "B")]))   # ['B', 'C', 'D', 'A']
```
:::explain
`heapq` keeps the smallest tuple first. Tuples compare element by element, so equal f values are ordered by the node name.
:::end

:::program medium | A* on a graph with an h table | Exam practice
Write `astar(adj, h, start, goal)` returning `(path, cost)`, or `(None, None)`. `adj[n]` is a list of `(m, cost)` and `h` is a dict. Test the goal on pop.
:::starter
```python norun
import heapq
def astar(adj, h, start, goal):
    # write your code here
    pass

print(astar(adj, h, "S", "G"))   # (['S', 'A', 'B', 'C', 'G'], 8)
```
:::tests
```python norun
adj = {"S": [("A", 1), ("B", 4)], "A": [("B", 2), ("C", 5)], "B": [("C", 2)], "C": [("G", 3)], "G": []}
h = {"S": 5, "A": 4, "B": 2, "C": 1, "G": 0}
assert astar(adj, h, "S", "G") == (["S", "A", "B", "C", "G"], 8)
assert astar({"S": [], "G": []}, {"S": 1, "G": 0}, "S", "G") == (None, None)
assert astar(adj, h, "G", "G") == (["G"], 0)
```
:::solution
```python
import heapq

def astar(adj, h, start, goal):
    heap = [(h[start], 0, start, [start])]
    best = {start: 0}
    while heap:
        f, g, node, path = heapq.heappop(heap)
        if node == goal:
            return path, g
        if g > best.get(node, float("inf")):
            continue
        for m, c in adj[node]:
            g2 = g + c
            if g2 < best.get(m, float("inf")):
                best[m] = g2
                heapq.heappush(heap, (g2 + h[m], g2, m, path + [m]))
    return None, None

adj = {"S": [("A", 1), ("B", 4)], "A": [("B", 2), ("C", 5)], "B": [("C", 2)], "C": [("G", 3)], "G": []}
h = {"S": 5, "A": 4, "B": 2, "C": 1, "G": 0}
print(astar(adj, h, "S", "G"))   # (['S', 'A', 'B', 'C', 'G'], 8)
```
:::explain
Heap entries are `(f, g, node, path)`. Pop the smallest f, return when it's the goal, and push each neighbour whose new g beats the best known. This is the same search as simulation 1 on the A* tab.
:::end

:::program medium | Uniform cost search | Exam practice
Write `ucs(adj, start, goal)` returning `(path, cost)`: A* with h = 0.
:::starter
```python norun
import heapq
def ucs(adj, start, goal):
    # write your code here
    pass

print(ucs({"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}, "S", "G"))   # (['S', 'A', 'G'], 2)
```
:::tests
```python norun
assert ucs({"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}, "S", "G") == (["S", "A", "G"], 2)
assert ucs({"S": [], "G": []}, "S", "G") == (None, None)
```
:::solution
```python
import heapq

def ucs(adj, start, goal):
    heap = [(0, start, [start])]
    best = {start: 0}
    while heap:
        g, node, path = heapq.heappop(heap)
        if node == goal:
            return path, g
        if g > best[node]:
            continue
        for m, c in adj[node]:
            if g + c < best.get(m, float("inf")):
                best[m] = g + c
                heapq.heappush(heap, (g + c, m, path + [m]))
    return None, None

print(ucs({"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}, "S", "G"))   # (['S', 'A', 'G'], 2)
```
:::explain
UCS orders the queue by g only. It's always optimal (with non-negative costs), but it doesn't use any knowledge of where the goal is.
:::end

:::program hard | Check admissibility | Exam practice
Given `adj`, an h table and the goal, write `admissible(adj, h, goal)` returning True if h never overestimates the true cheapest cost to the goal. (Compute the true costs with UCS from every node.)
:::starter
```python norun
import heapq
def true_cost(adj, start, goal):
    # write your code here
    pass

def admissible(adj, h, goal):
    # write your code here
    pass

print(admissible(adj, {"S": 3, "A": 2, "B": 5, "G": 0}, "G"), admissible(adj, {"S": 5, "A": 9, "B": 3, "G": 0}, "G"))   # True False
```
:::tests
```python norun
adj = {"S": [("A", 1), ("B", 2)], "A": [("G", 2)], "B": [("G", 5)], "G": []}
assert admissible(adj, {"S": 3, "A": 2, "B": 5, "G": 0}, "G") is True
assert admissible(adj, {"S": 5, "A": 9, "B": 3, "G": 0}, "G") is False
```
:::solution
```python
import heapq

def true_cost(adj, start, goal):
    heap = [(0, start)]
    best = {start: 0}
    while heap:
        g, n = heapq.heappop(heap)
        if n == goal:
            return g
        if g > best[n]:
            continue
        for m, c in adj[n]:
            if g + c < best.get(m, float("inf")):
                best[m] = g + c
                heapq.heappush(heap, (g + c, m))
    return float("inf")

def admissible(adj, h, goal):
    return all(h[n] <= true_cost(adj, n, goal) for n in adj)

adj = {"S": [("A", 1), ("B", 2)], "A": [("G", 2)], "B": [("G", 5)], "G": []}
print(admissible(adj, {"S": 3, "A": 2, "B": 5, "G": 0}, "G"), admissible(adj, {"S": 5, "A": 9, "B": 3, "G": 0}, "G"))   # True False
```
:::explain
h is admissible when h(n) ≤ h*(n) for every node. h* is the real cheapest cost to the goal, computed here with UCS from each node. (The second table is simulation 4's: h(A) = 9 > 2.)
:::end

:::program hard | Check consistency | Exam practice
Write `consistent(adj, h)` returning True if h(n) ≤ cost(n, m) + h(m) for every edge.
:::starter
```python norun
def consistent(adj, h):
    # write your code here
    pass

print(consistent(adj, {"S": 4, "A": 1, "B": 5, "C": 1, "G": 0}))   # False
```
:::tests
```python norun
adj = {"S": [("A", 1), ("B", 2)], "A": [("C", 4)], "B": [("C", 1)], "C": [("G", 4)], "G": []}
assert consistent(adj, {"S": 4, "A": 1, "B": 5, "C": 1, "G": 0}) is False
assert consistent(adj, {"S": 3, "A": 2, "B": 2, "C": 1, "G": 0}) is True
```
:::solution
```python
def consistent(adj, h):
    for n in adj:
        for m, c in adj[n]:
            if h[n] > c + h[m]:
                return False
    return True

adj = {"S": [("A", 1), ("B", 2)], "A": [("C", 4)], "B": [("C", 1)], "C": [("G", 4)], "G": []}
print(consistent(adj, {"S": 4, "A": 1, "B": 5, "C": 1, "G": 0}))   # False
```
:::explain
Consistency is a local check on every edge (the triangle inequality). Simulation 5's h fails on B→C: 5 > 1 + 1.
:::end

:::program hard | A* on a grid | Exam practice
Write `grid_astar(grid)` for a list of strings with `S`, `G`, `.` (free) and `#` (wall), moving 4 ways at cost 1 with the Manhattan heuristic. Return the path length, or -1.
:::starter
```python norun
import heapq
def grid_astar(grid):
    # write your code here
    pass

print(grid_astar(["S.#.", "..#G", "...."]))   # 6
```
:::tests
```python norun
assert grid_astar(["S.#.", "..#G", "...."]) == 6
assert grid_astar(["SG"]) == 1
assert grid_astar(["S#G"]) == -1
```
:::solution
```python
import heapq

def grid_astar(grid):
    R, C = len(grid), len(grid[0])
    find = lambda ch: next((r, c) for r in range(R) for c in range(C) if grid[r][c] == ch)
    start, goal = find("S"), find("G")
    h = lambda r, c: abs(r - goal[0]) + abs(c - goal[1])
    heap = [(h(*start), 0, start)]
    best = {start: 0}
    while heap:
        f, g, (r, c) = heapq.heappop(heap)
        if (r, c) == goal:
            return g
        if g > best[(r, c)]:
            continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != "#":
                if g + 1 < best.get((nr, nc), float("inf")):
                    best[(nr, nc)] = g + 1
                    heapq.heappush(heap, (g + 1 + h(nr, nc), g + 1, (nr, nc)))
    return -1

print(grid_astar(["S.#.", "..#G", "...."]))   # 6
```
:::explain
Cells are the nodes, the four neighbours are the edges (cost 1), and walls are skipped. The search loop is exactly the graph version with Manhattan distance as h.
:::end
