# A* Search

A* ("A-star") finds the **cheapest path** from a start to a goal by combining two numbers for every option: what it **has cost so far** and what it **probably still costs**. It's the algorithm behind game pathfinding, GPS-style routing and robot navigation, and the topic of *Offline 01*.

:::analogy Finding a tower in a city
You're walking to a tower you can see on the skyline. At every junction you think: "how far have I walked already?" (**g**) plus "how far is the tower in a straight line from here?" (**h**). You always continue from the junction where that **sum** is smallest. You never ignore the distance you've walked (that's what greedy people do), and you never ignore where the tower is (that's what a blind search does). That's A*.
:::

## 1. The vocabulary (learn these words for the viva)

:::term State / node
A situation the search can be in. In a graph problem it's a **vertex** (S, A, B, …). In A*'s bookkeeping, a *search node* is a vertex **plus the path used to reach it**, which is why the assignment's `State` stores a parent.
:::

| Term | Meaning | In the assignment |
|---|---|---|
| **Edge cost** c(n, m) | price of moving n → m | the 3rd number on an edge line |
| **g(n)** | actual cost of the path found from the start to n | `State.g` |
| **h(n)** (heuristic) | *estimate* of the cheapest cost from n to the goal | Euclidean distance to G |
| **h\*(n)** | the *true* cheapest cost from n to the goal (unknown during search) | — |
| **f(n) = g(n) + h(n)** | estimated cost of the best full solution passing through n | `State.f` |
| **Frontier / open list** | discovered states waiting to be expanded | `minQ` (priority queue) |
| **Expand** | take a state out and generate its successors | the `for` loop over `adjlist` |
| **Explored / closed set** | states already expanded | `best_g` plays this role |
| **Admissible** | h never overestimates: h(n) ≤ h\*(n) | Euclidean is admissible *only if* edge costs ≥ straight-line lengths |
| **Consistent (monotone)** | h(n) ≤ c(n, m) + h(m) on every edge | the triangle inequality |
| **Complete** | always finds a solution if one exists | A* (finite graph, positive costs) |
| **Optimal** | the solution found has the minimum cost | A* *if* h is admissible |

## 2. Where A* sits in the search family

All of these are the **same loop** ("pop the best state, expand it"). They differ only in **which state counts as best**:

| Algorithm | Picks the state with the smallest… | Data structure | Optimal? | Uses the goal's location? |
|---|---|---|---|---|
| Breadth-first (BFS) | depth (number of edges) | FIFO queue | only if all costs are equal | no |
| Depth-first (DFS) | – (newest first) | stack | no | no |
| **Uniform cost (UCS)** = Dijkstra | **g** | priority queue | ✅ yes | no |
| **Greedy best-first** | **h** | priority queue | ❌ no | yes |
| **A\*** | **f = g + h** | priority queue | ✅ yes, if h is admissible | yes |

:::boss Two ways to remember A*
A* = **UCS with a sense of direction** (add h so it stops exploring away from the goal), or **Greedy with a conscience** (add g so it stops following cheap-looking but expensive routes). With `h = 0`, A* *is* UCS. With `g` ignored, it *is* Greedy.
:::

## 3. The algorithm, step by step

```text
put State(start, parent=None, g=0, f=h(start)) in a min priority queue
while the queue is not empty:
    curr ← pop the state with the SMALLEST f
    if curr.node is the goal:
        follow parent links back to the start → that's the path; curr.g is its cost
        stop
    for each edge  curr.node → m  with cost c:
        g ← curr.g + c
        f ← g + h(m)
        push State(m, parent=curr, g, f)
if the queue empties: there is no path
```

Three details make or break it:

1. **Goal test on POP, not on push.** When the goal is first *pushed*, a cheaper route to it may still be hiding in the queue. Only when the goal has the smallest f of everything left can we be sure (with an admissible h).
2. **The same node can be in the queue several times** (reached by different paths). Each copy is a separate `State` with its own `g` and `parent`.
3. **Remember the best g per node** (`best_g`). Pushing a copy that's *more expensive* than one already found is pointless, and skipping it guarantees the search ends even on graphs with cycles and no path.

## 4. A full trace by hand (Sample 2)

Nodes S(1, 2), A(2, 2), G(4, 5); edges S→A 1, A→G 1, S→G 10.

| node | h = distance to G(4, 5) |
|---|---|
| S | √(3² + 3²) = **4.243** |
| A | √(2² + 3²) = **3.606** |
| G | **0** |

| step | popped (smallest f) | is it G? | pushed (g, h, f) | queue after the step |
|---|---|---|---|---|
| 0 | – | – | S (0, 4.243, **4.243**) | S:4.243 |
| 1 | S, f = 4.243 | no | A (0+1 = 1, 3.606, **4.606**); G (0+10 = 10, 0, **10**) | A:4.606, G:10 |
| 2 | A, f = 4.606 | no | G (1+1 = 2, 0, **2**) | G:2 (via A), G:10 (direct) |
| 3 | G via A, f = **2** | ✅ yes | – | stop |

Backtrack G → A → S, then reverse: **S – A – G, cost 2**. The direct edge S→G (cost 10) was pushed but never popped. That's A* saving work: its f was too big.

Now watch the same thing happen interactively. **Step ▶** pops one state at a time, and the table shows the priority queue with its g, h and f.

:::widget astar-graph
3
S 1 2
A 2 2
G 4 5
3
S A 1
A G 1
S G 10
S
G
:::

**How to use it:** edit the input (it's the assignment's exact format) or click a sample chip. Switch the **Algorithm** to compare A*, UCS and Greedy on the same graph. Tick **🎯 Predict the next pop** to quiz yourself before each step: click the queue row you think comes out next. Open **🔬 Check the heuristic** to see whether h is admissible and consistent, and whether the path found is truly optimal.

## 5. Heuristics: where the "intelligence" lives

A heuristic is an **educated guess** of the remaining cost. It must be **cheap to compute** (it runs for every pushed state) and, for optimal answers, **must never overestimate**.

| Problem | Typical heuristic | Admissible because… |
|---|---|---|
| Map / road network | straight-line (Euclidean) distance | no road is shorter than a straight line |
| Grid, 4-way moves (cost 1) | Manhattan \|dx\| + \|dy\| | you need at least that many moves |
| Grid, 8-way moves (cost 1 / √2) | octile: max + (√2 − 1)·min | the cheapest mix of straight and diagonal moves |
| 8-puzzle | number of misplaced tiles, or the sum of Manhattan distances of tiles | each misplaced tile needs ≥ 1 move (≥ its Manhattan distance) |
| No idea | h = 0 | trivially ≤ anything (A* becomes UCS) |

:::tip How to invent an admissible heuristic: relax the problem
Remove a rule and solve the easier problem exactly. "Tiles may jump anywhere" gives *misplaced tiles*. "Tiles may slide over each other" gives *Manhattan distance*. "The robot may fly over walls" gives *straight-line distance*. A relaxed problem's answer can never be more than the real one, so it's admissible automatically.
:::

**Dominance:** if h₂(n) ≥ h₁(n) for every n and both are admissible, h₂ **dominates** h₁ and A* with h₂ never expands more nodes. Bigger (but still admissible) is better: Manhattan beats misplaced tiles on the 8-puzzle. The perfect heuristic h = h\* expands *only* the nodes on the optimal path.

## 6. Why A* is optimal (and when it isn't)

:::deep Proof sketch: admissible h ⇒ the first goal popped is optimal
Let C\* be the optimal cost. Suppose A* pops a goal state G₂ with cost g(G₂) > C\*. Before that pop, some state n on the optimal path is still in the queue (the start was on it, and an optimal-path node is always in the frontier until the goal is reached). For that n: f(n) = g(n) + h(n) ≤ g(n) + h\*(n) = C\* < g(G₂) = f(G₂), because h(goal) = 0. So n has a **smaller f** and would be popped before G₂. Contradiction. So the goal is popped with cost C\*. The key step is h(n) ≤ h\*(n): that's admissibility.
:::

### Sample 1: a heuristic that lies

Sample 1's coordinates put **A at (6, 0)**, as far from G(0, 0) as S. So h(A) = 6, but the real remaining cost from A is A→B→G = 2 + 1 = **3**. The heuristic **overestimates at A** (6 > 3), so A is *not admissible*, and the optimality proof breaks.

| step | pop | pushes (g, h, f) | queue after |
|---|---|---|---|
| 0 | – | S (0, 6, 6) | S:6 |
| 1 | S, f = 6 | A (1, 6, **7**), C (2, 2, **4**), D (4, 1, **5**) | C:4, D:5, A:7 |
| 2 | C, f = 4 | S (2+2 = 4, 6, **10**), G (2+4 = 6, 0, **6**) | D:5, G:6, A:7, S:10 |
| 3 | D, f = 5 | G (4+4 = 8, 0, **8**) | G:6, A:7, G:8, S:10 |
| 4 | G, f = **6** | goal ✓ | – |

A* answers **S – C – G, cost 6**: exactly the expected output. But **S – A – B – G costs 1 + 2 + 1 = 4**! A (f = 7) was waiting in the queue, and its f was inflated by the lying heuristic, so the goal (f = 6) came out first. Load Sample 1 in the visualiser above and open **🔬 Check the heuristic** to see the overestimate flagged in red.

:::trap What this means for your viva
Your program must print **S – C – G, 6** (that's A* run correctly with the given heuristic). If asked "is that the shortest path?", the right answer is: **no, S–A–B–G costs 4. A* is only guaranteed optimal when the heuristic is admissible, and here Euclidean distance overestimates at A because the edge costs aren't real distances.**
:::

:::note Consistency, briefly
A heuristic is **consistent** if h(n) ≤ c(n, m) + h(m) for every edge n → m: h drops by at most the edge cost along any edge. Consistent ⇒ admissible, and with a consistent h, f never decreases along a path. Then the **first time a node is popped, its g is already optimal**, so a closed set never needs to re-open nodes. Euclidean distance on a real road map is consistent (triangle inequality).
:::

## 7. Implementation 1: `heapq`, the minimal version

`heapq` turns a plain list into a min-heap. We push **tuples** `(f, tie_breaker, g, node, parent_info)`: Python compares tuples left to right, so the smallest f comes out first. The counter breaks ties so Python never has to compare the later items.

```python
import heapq, math, itertools

coords = {"S": (1, 2), "A": (2, 2), "G": (4, 5)}
adj = {"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}
start, goal = "S", "G"

def h(n):
    (x1, y1), (x2, y2) = coords[n], coords[goal]
    return math.hypot(x1 - x2, y1 - y2)

tie = itertools.count()                                  # 0, 1, 2, … to break f ties
frontier = [(h(start), next(tie), 0, start, None)]       # (f, tie, g, node, parent_entry)
best_g = {start: 0}
while frontier:
    f, _, g, node, parent = heapq.heappop(frontier)      # smallest f
    if node == goal:
        path, entry = [], (f, _, g, node, parent)
        while entry:                                     # backtrack
            path.append(entry[3]); entry = entry[4]
        print("path:", " – ".join(reversed(path)), "cost:", g)
        break
    for m, c in adj[node]:
        g2 = g + c
        if g2 < best_g.get(m, math.inf):
            best_g[m] = g2
            heapq.heappush(frontier, (g2 + h(m), next(tie), g2, m, (f, _, g, node, parent)))
else:
    print("no path")
```

Step through it and watch `frontier` in memory: it's a list kept in **heap order**, and `heappop` always removes the smallest f. The `while … else` prints "no path" only if the loop ran out without `break`.

## 8. Implementation 2: the assignment's style (State class + PriorityQueue)

```python
import math
from queue import PriorityQueue

class State:
    def __init__(self, nid, parent, g, f):
        self.nid, self.parent, self.g, self.f = nid, parent, g, f
    def __lt__(self, other):                 # PriorityQueue uses <  → smaller f first
        return (self.f, -self.g) < (other.f, -other.g)
    def __str__(self):
        return f"{self.nid}(g={self.g}, f={self.f:.2f})"

q = PriorityQueue()
q.put(State("S", None, 0, 4.24))
q.put(State("A", None, 1, 4.61))
q.put(State("G", None, 10, 10.0))
q.put(State("G", None, 2, 2.0))                # same node id, different path!
while not q.empty():
    print(q.get())                             # comes out in f order
```

:::tip Why `__lt__` matters
`PriorityQueue` (like `heapq`) only knows how to compare items with `<`. Without `__lt__`, pushing two `State`s raises **TypeError: '<' not supported between instances of 'State' and 'State'**. `(self.f, -self.g) < (other.f, -other.g)` means "smaller f first; on a tie, the one with **larger g** (closer to the goal) first". `queue.PriorityQueue` is thread-safe and slightly slower. `heapq` on a list is the usual choice for algorithms.
:::

### Reconstructing the path

```python
class State:
    def __init__(self, nid, parent):
        self.nid, self.parent = nid, parent

s = State("S", None); a = State("A", s); b = State("B", a); g = State("G", b)
path = []
node = g
while node is not None:          # walk the parent links: G → B → A → S
    path.append(node.nid)
    node = node.parent
path.reverse()                   # S → A → B → G
print(" – ".join(path))
```

## 9. A* on a grid (the game / robot version)

Here every cell is a node, the moves go up, down, left and right with cost 1, and **Manhattan distance** is the admissible heuristic. **Draw walls** with the mouse, move the start and goal, and press **📊 Compare all** to see how many cells each algorithm expands.

:::widget astar-grid
:::

What to notice:
- **Uniform cost** (h = 0) spreads like a circle in every direction: optimal, but it expands the most cells.
- **A\*** stretches toward the goal: the same optimal cost with far fewer expansions.
- **Greedy** rushes straight at the goal and hugs walls: very few expansions, but it can return a longer path (try a U-shaped wall).
- **Manhattan × 3** is *inadmissible*: fast, and often not optimal. That's the trade-off called **weighted A\***.

```python
import heapq

grid = ["S..#....",
        ".#.#.##.",
        ".#...#..",
        ".####.#.",
        "......#G"]
R, C = len(grid), len(grid[0])
find = lambda ch: next((r, c) for r in range(R) for c in range(C) if grid[r][c] == ch)
start, goal = find("S"), find("G")
h = lambda r, c: abs(r - goal[0]) + abs(c - goal[1])        # Manhattan: admissible for 4-way moves

frontier = [(h(*start), 0, start)]
best_g, parent = {start: 0}, {start: None}
while frontier:
    f, g, cell = heapq.heappop(frontier)
    if cell == goal:
        break
    if g > best_g[cell]:
        continue                                            # outdated entry
    r, c = cell
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != "#":
            if g + 1 < best_g.get((nr, nc), float("inf")):
                best_g[(nr, nc)] = g + 1
                parent[(nr, nc)] = cell
                heapq.heappush(frontier, (g + 1 + h(nr, nc), g + 1, (nr, nc)))

rows = [list(row) for row in grid]
cell = parent[goal]
while cell != start:                                        # mark the path
    rows[cell[0]][cell[1]] = "*"
    cell = parent[cell]
print("\n".join("".join(row) for row in rows))
print("path length:", best_g[goal])
```

## 10. Complexity and variants

- **Time:** O(b^d) in the worst case (b = branching factor, d = solution depth), the same as BFS. A good heuristic cuts it dramatically. The *effective branching factor* measures how much.
- **Space:** O(b^d) too. A* keeps every frontier state in memory, and **memory, not time, is usually what runs out**.
- With a binary heap, each push and pop is O(log N). With a closed set on a graph with V nodes and E edges and a consistent h, A* is O((V + E) log V), like Dijkstra.

| Variant | Idea | Why |
|---|---|---|
| **Weighted A\*** | f = g + w·h with w > 1 | much faster, path cost ≤ w × optimal |
| **IDA\*** | depth-first search with an f-limit, raised each round | memory O(d) instead of O(b^d) |
| **Bidirectional A\*** | search from both ends, meet in the middle | fewer expansions on big maps |
| **Jump Point Search** | skips symmetric paths on uniform grids | game pathfinding |
| **D\* Lite / LPA\*** | repairs the old search when the map changes | robots discovering obstacles |

## 11. The assignment: Offline 01, explained block by block

**Task:** read a **directed** graph with node coordinates from `input.txt`, run A* with **h = Euclidean distance to the goal**, and print the path and its cost. The input is V, then V lines `id x y`, then E, then E lines `from to cost`, then the start and the goal.

Your notebook `A* search/Solution/Astar_solution.ipynb` has **five code cells**. Each one is explained below with:
- **a runnable example**: open **👣 Step by step** on it and watch every variable change
- **a line-by-line table**: what each line does and why
- **viva questions** you could be asked about that block, with answers

The code is **identical** to your notebook. Only the small *setup* lines at the top of some examples are extra: they recreate what the earlier cells produced, so each example runs on its own.

### Block 1 · Input: reading `input.txt`

```python
SAMPLE = "6\nS 6 0\nA 6 0\nB 1 0\nC 2 0\nD 1 0\nG 0 0\n9\nS A 1\nS C 2\nS D 4\nA B 2\nB A 2\nB G 1\nC S 2\nC G 4\nD G 4\nS\nG\n"
open('input.txt', 'w').write(SAMPLE)          # setup only: on your computer input.txt already exists

coords = {}
adjlist = {}
with open('input.txt', 'r') as f:
    V = int(f.readline())
    for i in range(V):
        strs = f.readline().split()
        nid, x, y = strs[0], int(strs[1]), int(strs[2])
        coords[nid] = (x, y)
        adjlist[nid] = []

    E = int(f.readline())
    for i in range(E):
        strs = f.readline().split()
        n1, n2, c = strs[0], strs[1], int(strs[2])
        adjlist[n1].append((n2, c))

    startnid = f.readline().strip()
    goalnid = f.readline().strip()

print(coords)
print(adjlist)
print(repr(startnid), repr(goalnid))
```

| Line | What it does |
|---|---|
| `coords = {}` | An empty **dictionary**: node id → `(x, y)`. A dict gives O(1) lookup by name: `coords['S']` → `(6, 0)`. |
| `adjlist = {}` | Node id → list of `(neighbour, cost)` pairs: the **adjacency list** representation of the graph. |
| `with open('input.txt', 'r') as f:` | Opens the file **for reading**. `with` closes it automatically when the block ends, even after an error. `f` is a file object. |
| `V = int(f.readline())` | `readline()` reads the **next line** as text (`"6\n"`). `int()` ignores the newline and gives `6`. |
| `for i in range(V):` | Repeats once per node line (V times). `i` itself isn't used. |
| `strs = f.readline().split()` | `"S 6 0\n"` → `['S', '6', '0']`. `split()` with no argument splits on whitespace and drops the `\n`. |
| `nid, x, y = strs[0], int(strs[1]), int(strs[2])` | **Tuple unpacking**: the name stays a string, and the coordinates become integers. |
| `coords[nid] = (x, y)` | Stores the position as a **tuple** (a fixed pair). |
| `adjlist[nid] = []` | Gives **every** node an empty list, including nodes with no outgoing edges like G. Without it, `adjlist['G']` would raise `KeyError` later. |
| `E = int(f.readline())` | The number of edges. |
| `n1, n2, c = strs[0], strs[1], int(strs[2])` | From node, to node, and the cost as an integer. |
| `adjlist[n1].append((n2, c))` | Adds the edge **only to n1's list**: the graph is **directed**. `S A 1` means you can go S → A, not A → S. |
| `startnid = f.readline().strip()` | Reads `"S\n"`, and `.strip()` removes the newline. Without it, `"G\n" == "G"` is False and the goal is never recognised. |

:::note Viva questions on the input
- **Why a dictionary and not a list?** Nodes are named by letters. A dict maps a name to its data directly in O(1).
- **What is `adjlist['S']` for sample 1?** `[('A', 1), ('C', 2), ('D', 4)]`, each pair being a neighbour and the edge cost.
- **Why `adjlist[nid] = []` in the first loop?** So every node has a key, even one with no outgoing edges (G). Otherwise A* would crash with `KeyError` when it reaches that node.
- **Why `.strip()` on the start and goal?** `readline()` keeps the `\n`. The goal test compares strings, and `"G\n"` isn't `"G"`.
- **How would you handle an undirected graph?** Also add the reverse edge: `adjlist[n2].append((n1, c))`.
- **What if the costs were decimals?** Use `float(strs[2])` instead of `int`.
:::

### Block 2 · Heuristic: Euclidean distance to the goal

```python
import math
coords = {'S': (6, 0), 'A': (6, 0), 'B': (1, 0), 'C': (2, 0), 'D': (1, 0), 'G': (0, 0)}   # setup (from block 1)
goalnid = 'G'

def heuristic(nid):
    x1, y1 = coords[nid]
    x2, y2 = coords[goalnid]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

for node in coords:
    print(node, heuristic(node))
print(heuristic('A'), "but the real cheapest cost from A to G is A→B→G = 3")
```

| Line | What it does |
|---|---|
| `def heuristic(nid):` | Takes a node **id** and returns the estimated cost from that node to the goal. The assignment requires a function with this name. |
| `x1, y1 = coords[nid]` | Looks up the node's position and unpacks the tuple into two numbers. |
| `x2, y2 = coords[goalnid]` | The **goal's** position. `goalnid` is a global variable, and *reading* a global inside a function needs no `global` keyword. |
| `return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)` | The **Euclidean (straight-line) distance** √((x₁−x₂)² + (y₁−y₂)²). `**` is power. |

:::note Viva questions on the heuristic
- **Distance to what?** To the **goal**, never to the start. h estimates the *remaining* cost.
- **What is h(goal)?** 0. The distance from G to itself is 0, so for the goal f = g, the real cost.
- **Is it admissible?** Only if no path is shorter than the straight line, which holds when edge costs are real distances. In sample 1, h(A) = 6 but A → B → G costs 3, so it **overestimates** (not admissible). That's why the answer is cost 6 and not 4.
- **Why is it cheap enough?** It's O(1): a few multiplications and a square root.
- **Other ways to write it?** `math.dist(coords[nid], coords[goalnid])` or `math.hypot(x1 - x2, y1 - y2)`.
:::

### Block 3 · The State class

```python
from queue import PriorityQueue

class State:
    def __init__(self, nid, parent, g, f):
        self.nid = nid
        self.parent = parent
        self.g = g
        self.f = f

    def __lt__(self, other):
        if self.f != other.f:
            return self.f < other.f
        return self.g > other.g

    def __eq__(self, other):
        return self.nid == other.nid and self.g == other.g

    def __str__(self):
        return f"{self.nid} (g={self.g}, f={self.f:.3f})"

start = State('S', None, 0, 6.0)          # demo: the start state, then two children
a = State('A', start, 1, 7.0)
c = State('C', start, 2, 4.0)
print(c < a)                              # calls c.__lt__(a)
print(c)                                  # calls c.__str__()
q = PriorityQueue()
q.put(a)
q.put(c)
print(q.get())                            # C comes out first: smaller f
print(c.parent)                           # C remembers it came from S
```

| Line | What it does |
|---|---|
| `class State:` | A blueprint for "a node **reached by one particular path**". |
| `def __init__(self, nid, parent, g, f):` | The **constructor**, run by `State('S', None, 0, 6.0)`. `self` is the new object being built. |
| `self.nid = nid` | Which graph node this is. |
| `self.parent = parent` | The **State** we came from (`None` for the start). Following these links backwards rebuilds the whole path. |
| `self.g = g` | The actual cost from the start to here along this path. |
| `self.f = f` | g + h: the estimated total cost through this state. **The queue sorts by this.** |
| `def __lt__(self, other):` | Defines `<` between two states. `PriorityQueue` uses it to decide which state is smallest. |
| `if self.f != other.f: return self.f < other.f` | Smaller f means higher priority. |
| `return self.g > other.g` | **Tie-break**: equal f, so prefer the larger g (it's deeper, closer to the goal). |
| `def __eq__` | Defines `==`: same node and same g. The template asks for it. The queue itself doesn't need it. |
| `def __str__` | What `print(state)` shows. `:.3f` = 3 decimal places. |

:::note Viva questions on the State class
- **Why store the parent *State* and not just the parent's name?** The same node can be reached by different paths (sample 1 has two different G states and two S states). Each State is one path, and its parent chain rebuilds exactly that path.
- **What happens without `__lt__`?** `PriorityQueue` can't compare two objects and raises `TypeError: '<' not supported between instances of 'State' and 'State'`.
- **Why the tie-break on g?** When two states have equal f, the one with more cost already paid has less estimated cost left, so it's usually closer to the goal. Any consistent rule works. This one is common.
- **What is `self`?** The object the method is called on: in `c < a`, `self` is `c` and `other` is `a`.
- **Why are there "different State objects with the same node id"?** That's what the assignment's note means. A node reached twice gets two states with different g and parent.
:::

### Block 4 · A* search

```python
import math
from queue import PriorityQueue
coords = {'S': (6, 0), 'A': (6, 0), 'B': (1, 0), 'C': (2, 0), 'D': (1, 0), 'G': (0, 0)}   # setup (blocks 1-3)
adjlist = {'S': [('A', 1), ('C', 2), ('D', 4)], 'A': [('B', 2)], 'B': [('A', 2), ('G', 1)],
           'C': [('S', 2), ('G', 4)], 'D': [('G', 4)], 'G': []}
goalnid = 'G'
def heuristic(nid):
    return math.dist(coords[nid], coords[goalnid])
class State:
    def __init__(self, nid, parent, g, f):
        self.nid, self.parent, self.g, self.f = nid, parent, g, f
    def __lt__(self, other):
        return (self.f, -self.g) < (other.f, -other.g)

def astar(startnid, goalnid):
    minQ = PriorityQueue()
    g = 0
    h = heuristic(startnid)
    f = g + h
    minQ.put(State(startnid, None, g, f))

    while not minQ.empty():
        currstate = minQ.get()
        if currstate.nid == goalnid:
            return currstate
        for m, cost in adjlist[currstate.nid]:
            g = currstate.g + cost
            h = heuristic(m)
            f = g + h
            minQ.put(State(m, currstate, g, f))
    return None

goal_state = astar('S', 'G')
print(goal_state.nid, goal_state.g)
```

Step through it and keep an eye on **`minQ`** in the memory panel: it lists every state inside the queue, each with its `nid`, `g`, `f` and an arrow to its `parent`.

| Line | What it does |
|---|---|
| `def astar(startnid, goalnid):` | Runs the search and **returns the goal state** (which carries the path and the cost), or `None`. |
| `minQ = PriorityQueue()` | An empty **min priority queue**. `get()` always removes the **smallest** item (by `__lt__`, so the smallest f). |
| `g = 0` | The start costs nothing to reach. |
| `h = heuristic(startnid)` | Estimated distance from the start to the goal. |
| `f = g + h` | The start's priority. |
| `minQ.put(State(startnid, None, g, f))` | The first entry. `parent=None` marks the beginning of every path. |
| `while not minQ.empty():` | Keep going while there are unexplored states. |
| `currstate = minQ.get()` | **Extract-min**: take out the state with the smallest f. This is the "best-looking" option right now. |
| `if currstate.nid == goalnid:` | **Goal test when popped.** If the goal has the smallest f, no cheaper option is left in the queue (with an admissible h). |
| `return currstate` | Stop the search. The returned state knows its g (the total cost) and its parent chain (the path). |
| `for m, cost in adjlist[currstate.nid]:` | **Expand**: visit every outgoing edge. Each item is a `(neighbour, cost)` tuple, unpacked into `m` and `cost`. |
| `g = currstate.g + cost` | Cost to reach m **through this path** = the cost so far + this edge. |
| `h = heuristic(m)` | m's estimated remaining cost. |
| `f = g + h` | m's priority. |
| `minQ.put(State(m, currstate, g, f))` | Push a new state for m, remembering `currstate` as its parent. |
| `return None` | The queue ran empty and the goal was never popped: **no path**. |

**What happens on sample 1** (the same pops you'll see in the step-through):

| step | `currstate = minQ.get()` | is it G? | pushed: node (g, h, f) | `minQ` after the step (sorted by f) |
|---|---|---|---|---|
| 0 | – | – | S (0, 6, **6**) | S:6 |
| 1 | S (f = 6) | no | A (1, 6, **7**), C (2, 2, **4**), D (4, 1, **5**) | C:4, D:5, A:7 |
| 2 | C (f = 4) | no | S (2+2 = 4, 6, **10**), G (2+4 = 6, 0, **6**) | D:5, G:6, A:7, S:10 |
| 3 | D (f = 5) | no | G (4+4 = 8, 0, **8**) | G:6, A:7, G:8, S:10 |
| 4 | G (f = 6) | ✅ yes | – | return G (g = 6) |

:::note Viva questions on the search loop
- **Why test for the goal when popping and not when pushing?** At step 2, G is pushed with g = 6, but a cheaper G could still come from another state in the queue. Only when G has the smallest f of everything left is its cost final (with an admissible h).
- **Why is S pushed again at step 2?** The edge C → S exists, and the pseudocode pushes **every** neighbour (there's no visited check). That copy has f = 10, so it waits at the back and never gets popped.
- **Can it loop forever?** Only if the goal is unreachable and the graph has a cycle: then it keeps pushing more expensive copies around the cycle. Keeping the cheapest g per node (`best_g`) prevents that. Toggle "skip worse duplicates" in the visualiser below to compare.
- **What does `minQ.get()` cost?** O(log n): it's a binary heap underneath.
- **Why return the state, not the path?** The state holds everything: `g` is the cost, and the parent chain is the path. The output cell turns it into text.
- **What if two states have the same f?** `__lt__` picks the larger g first.
- **What changes for UCS or Greedy?** UCS: `f = g` (h = 0). Greedy: `f = h`. Everything else stays the same.
:::

### Block 5 · Output: rebuild the path and print it

```python
class State:                                    # setup: the goal state chain A* returned for sample 1
    def __init__(self, nid, parent, g, f):
        self.nid, self.parent, self.g, self.f = nid, parent, g, f
s = State('S', None, 0, 6.0)
c = State('C', s, 2, 4.0)
goal_state = State('G', c, 6, 6.0)

if goal_state is None:
    print("No path found")
else:
    path = []
    state = goal_state
    while state is not None:
        path.append(state.nid)
        state = state.parent
    path.reverse()
    print("Solution path", " – ".join(path))
    print("Solution cost", goal_state.g)
```

| Line | What it does |
|---|---|
| `if goal_state is None:` | A* returned `None` (no path). Use `is` to compare with `None`. |
| `path = []` | We'll collect the node names here. |
| `state = goal_state` | Start at the goal… |
| `while state is not None:` | …and walk backwards until we pass the start (whose parent is `None`). |
| `path.append(state.nid)` | Record this node: G, then C, then S. |
| `state = state.parent` | Step back one edge along the path. |
| `path.reverse()` | We collected goal → start, so reverse it to start → goal: `['S', 'C', 'G']`. |
| `" – ".join(path)` | Glue the names with " – " between them: `S – C – G`. |
| `print("Solution cost", goal_state.g)` | The goal state's g **is** the total path cost: 0 + 2 + 4 = 6. |

:::note Viva questions on the output
- **Why reverse?** Each state only knows its parent, so we can only walk backwards (goal → start).
- **Why is the cost `goal_state.g`?** g adds up every edge cost along the path, so at the goal it's the total.
- **Another way to rebuild the path?** Recursion: `def show(s): return [] if s is None else show(s.parent) + [s.nid]`.
:::

### The whole program at once

This is exactly your notebook (the first two lines create `input.txt` for this page). Step through all of it, or change `SAMPLE` with **✎ Edit & run** to try sample 2 or your own graph.

```python
SAMPLE = "6\nS 6 0\nA 6 0\nB 1 0\nC 2 0\nD 1 0\nG 0 0\n9\nS A 1\nS C 2\nS D 4\nA B 2\nB A 2\nB G 1\nC S 2\nC G 4\nD G 4\nS\nG\n"
open('input.txt', 'w').write(SAMPLE)

import math
from queue import PriorityQueue

coords = {}
adjlist = {}
with open('input.txt', 'r') as f:
    V = int(f.readline())
    for i in range(V):
        strs = f.readline().split()
        nid, x, y = strs[0], int(strs[1]), int(strs[2])
        coords[nid] = (x, y)
        adjlist[nid] = []
    E = int(f.readline())
    for i in range(E):
        strs = f.readline().split()
        n1, n2, c = strs[0], strs[1], int(strs[2])
        adjlist[n1].append((n2, c))
    startnid = f.readline().strip()
    goalnid = f.readline().strip()

def heuristic(nid):
    x1, y1 = coords[nid]
    x2, y2 = coords[goalnid]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

class State:
    def __init__(self, nid, parent, g, f):
        self.nid = nid
        self.parent = parent
        self.g = g
        self.f = f
    def __lt__(self, other):
        if self.f != other.f:
            return self.f < other.f
        return self.g > other.g
    def __eq__(self, other):
        return self.nid == other.nid and self.g == other.g
    def __str__(self):
        return f"{self.nid} (g={self.g}, f={self.f:.3f})"

def astar(startnid, goalnid):
    minQ = PriorityQueue()
    g = 0
    h = heuristic(startnid)
    f = g + h
    minQ.put(State(startnid, None, g, f))
    while not minQ.empty():
        currstate = minQ.get()
        if currstate.nid == goalnid:
            return currstate
        for m, cost in adjlist[currstate.nid]:
            g = currstate.g + cost
            h = heuristic(m)
            f = g + h
            minQ.put(State(m, currstate, g, f))
    return None

goal_state = astar(startnid, goalnid)
if goal_state is None:
    print("No path found")
else:
    path = []
    state = goal_state
    while state is not None:
        path.append(state.nid)
        state = state.parent
    path.reverse()
    print("Solution path", " – ".join(path))
    print("Solution cost", goal_state.g)
```

### The same search on the graph

This visualiser runs **exactly the notebook's algorithm** (every neighbour is pushed, as in the pseudocode). It's preloaded with Sample 1. Step through it and compare with the table in block 4, then try Sample 2.

:::widget astar-graph
6
S 6 0
A 6 0
B 1 0
C 2 0
D 1 0
G 0 0
9
S A 1
S C 2
S D 4
A B 2
B A 2
B G 1
C S 2
C G 4
D G 4
S
G
:::

### What each part earns you (20 marks)

| Part | Marks | The one-sentence answer |
|---|---|---|
| Input + heuristic | 6 | "`coords` and `adjlist` are dictionaries keyed by node id; edges are directed; `heuristic` is the straight-line distance to the goal." |
| A* search | 10 | "A min priority queue ordered by f = g + h; pop the smallest f, stop when it's the goal, otherwise push a new state for every neighbour with g = parent's g + edge cost." |
| Output | 4 | "Backtrack through the parent links from the goal state, reverse, join with ' – '; the cost is the goal state's g." |

### Viva questions about the whole program

1. **What do g, h and f mean?** g is the cost already paid from the start, h is the estimated cost still to go (Euclidean distance to G), and f = g + h is the estimated total through this state.
2. **Why a priority queue?** A* always expands the smallest f next. A heap gives that in O(log n) per operation.
3. **Why does Sample 1 give 6 when S–A–B–G costs 4?** h(A) = 6 > 3 = the true cost from A, so h overestimates. G (f = 6) is popped before A (f = 7) is ever expanded.
4. **When is A* guaranteed to find the cheapest path?** When h is **admissible**: h(n) ≤ the true remaining cost for every node.
5. **What would h = 0 give?** Uniform cost search (Dijkstra): always optimal, but it explores more.
6. **Complexity?** Worst case exponential, O(b^d) time and memory. A good heuristic expands far fewer states.
7. **What if the goal can't be reached?** The queue eventually empties and `astar` returns `None`, so it prints "No path found". On a graph with a cycle it can loop forever unless you add `best_g`.

## Tricks & tips

- **Precompute h** for every node once (`h = {n: heuristic(n) for n in coords}`) if it's expensive.
- **Tie-breaking** by larger g (deeper first) usually reaches the goal sooner when many states share an f.
- With `heapq`, always include a **counter** in the tuple. Two equal `(f, g)` would otherwise make Python compare the `State`s or nodes themselves.
- Print a **trace** (every pop and push with g, h, f) while debugging. It's also the best viva preparation.
- To test optimality, compare with **h = 0** (UCS). If the costs differ, your heuristic isn't admissible (or there's a bug).

## The most dangerous traps

:::trap A* mistakes that cost marks
1. **Goal test when pushing** instead of popping: it can return a non-optimal path.
2. **A heuristic to the wrong node** (distance to the *start*, or to the neighbour), or forgetting `sqrt`.
3. **Treating edges as undirected** when the input is directed (`S A 1` is only S → A).
4. **A plain `visited` set marked on push**: it can block a cheaper path discovered later. Use `best_g` (or mark visited on pop with a consistent h).
5. **No `__lt__`** in the State class: TypeError when the queue compares two states.
6. **Rebuilding the path from a `parent` dict keyed by node** when the same node has several states: keep the parent **state** (or update the parent only when g improves).
7. **Printing the path backwards**: backtracking goes goal → start, so reverse it.
:::

## 🍪 Predict the output

:::quiz
A state has g = 7 and h = 3. Another has g = 2 and h = 9. Which does **A\*** pop first, and which would **Greedy** pop first?
- [ ] A* pops the second, Greedy pops the first
- [x] A* pops the first (f = 10 < 11), Greedy pops the first too (h = 3 < 9)
- [ ] Both pop the second
A* compares f = g + h: 10 vs 11, so the first. Greedy compares h only: 3 vs 9, so also the first. They often agree. They differ when a state is cheap so far but looks far away, or the reverse.
:::

:::quiz
```python
import heapq
q = []
for item in [(5, "B"), (2, "C"), (5, "A"), (1, "D")]:
    heapq.heappush(q, item)
print([heapq.heappop(q)[1] for _ in range(4)])
```
What prints?
- [ ] `['D', 'C', 'B', 'A']`
- [x] `['D', 'C', 'A', 'B']`
- [ ] `['B', 'C', 'A', 'D']`
Tuples compare element by element: smallest f first (1, then 2). The two 5s tie, so the next element decides: `"A" < "B"`. That's why A* code adds a counter. Without one, the tie compares whatever comes next, and that can crash if it's a `State` object.
:::

:::quiz
Which heuristic is **admissible** for a 4-way grid where every move costs 1?
- [x] Manhattan distance |dx| + |dy|
- [ ] 2 × Manhattan distance
- [ ] The number of walls on the map
Manhattan distance is exactly the cost with no walls, and walls can only make the real path longer, so it never overestimates. Doubling it overestimates. The wall count has nothing to do with the distance to the goal.
:::

:::quiz
With an admissible heuristic, can A* return a path more expensive than optimal if it tests the goal **when pushing** instead of when popping?
- [x] Yes
- [ ] No, admissibility is enough
Sample 2 shows it: when S is expanded, G is pushed via the direct edge with g = 10. Testing on push would stop right there with cost 10, although S → A → G costs 2. The optimality proof relies on the goal being the smallest f when it is **popped**.
:::

## Practice problems

:::problem basic | Compute g, h, f by hand | heuristic, trace table
Coordinates: S(0, 0), A(3, 4), B(6, 0), G(6, 8). Edges: S→A 5, S→B 6, A→G 5, B→G 8. List the pops of A* in order with their g, h, f, and the final path.
:::hint
h(S) = 10, h(A) = √(9 + 16) = 5, h(B) = 8, h(G) = 0.
:::
:::solution
```python
import math, heapq
coords = {"S": (0, 0), "A": (3, 4), "B": (6, 0), "G": (6, 8)}
adj = {"S": [("A", 5), ("B", 6)], "A": [("G", 5)], "B": [("G", 8)], "G": []}
h = lambda n: math.dist(coords[n], coords["G"])
q = [(h("S"), 0, "S", "S")]
while q:
    f, g, n, path = heapq.heappop(q)
    print(f"pop {n}: g={g}, h={h(n):.1f}, f={f:.1f}   path {path}")
    if n == "G":
        break
    for m, c in adj[n]:
        heapq.heappush(q, (g + c + h(m), g + c, m, path + m))
```
:::explain
S (f = 10), then A (g = 5, h = 5, f = 10, ties with nothing smaller), then G via A (g = 10, f = 10). B (f = 6 + 8 = 14) is never popped. The path is **S → A → G, cost 10**. `math.dist` is the built-in Euclidean distance.
:::end

:::problem medium | Is this heuristic admissible? | Dijkstra on reversed edges
Write `check_admissible(coords, adj, goal)`, which computes the true cost h\*(n) from every node to the goal and reports every node where the Euclidean h overestimates. Run it on Sample 1.
:::solution
```python
import math, heapq

def true_costs(adj, goal):
    rev = {n: [] for n in adj}
    for n in adj:
        for m, c in adj[n]:
            rev[m].append((n, c))                # reverse every edge
    dist, q = {goal: 0}, [(0, goal)]
    while q:                                     # Dijkstra from the goal backwards
        d, u = heapq.heappop(q)
        if d > dist[u]:
            continue
        for v, c in rev[u]:
            if d + c < dist.get(v, math.inf):
                dist[v] = d + c
                heapq.heappush(q, (d + c, v))
    return dist

coords = {"S": (6, 0), "A": (6, 0), "B": (1, 0), "C": (2, 0), "D": (1, 0), "G": (0, 0)}
adj = {"S": [("A", 1), ("C", 2), ("D", 4)], "A": [("B", 2)], "B": [("A", 2), ("G", 1)],
       "C": [("S", 2), ("G", 4)], "D": [("G", 4)], "G": []}
hstar = true_costs(adj, "G")
for n in adj:
    h = math.dist(coords[n], coords["G"])
    flag = "OK" if h <= hstar.get(n, math.inf) else "OVERESTIMATES"
    print(f"{n}: h={h:.2f}  h*={hstar.get(n, math.inf)}  {flag}")
```
:::explain
**Reversing the edges** and running Dijkstra from the goal gives every node's true distance *to* the goal in one run. S (h = 6 > h\* = 4) and A (h = 6 > h\* = 3) both overestimate, which is exactly why Sample 1's A* misses the cost-4 path.
:::end

:::problem medium | A* vs Greedy on the same graph | evaluation functions
Run both on the "Greedy trap" graph (S(0,0), A(4,1), B(1,3), C(3,4), G(5,0); edges S→A 7, A→G 6, S→B 2, B→C 2, C→G 5) and compare the paths and costs.
:::solution
```python
import math, heapq
coords = {"S": (0, 0), "A": (4, 1), "B": (1, 3), "C": (3, 4), "G": (5, 0)}
adj = {"S": [("A", 7), ("B", 2)], "A": [("G", 6)], "B": [("C", 2)], "C": [("G", 5)], "G": []}
h = lambda n: math.dist(coords[n], coords["G"])

def search(use_g):
    q = [(h("S"), 0, "S", ["S"])]
    best = {"S": 0}
    while q:
        f, g, n, path = heapq.heappop(q)
        if n == "G":
            return path, g
        for m, c in adj[n]:
            g2 = g + c
            if g2 < best.get(m, math.inf):
                best[m] = g2
                heapq.heappush(q, ((g2 if use_g else 0) + h(m), g2, m, path + [m]))

print("A*    :", search(True))
print("Greedy:", search(False))
```
:::explain
Greedy sees A is closest to G (h = 1.41) and commits: S→A→G costs **13**. A* weighs the 7 already paid to reach A (f = 8.41) against B (f = 2 + 5 = 7), and finds S→B→C→G for **9**. The only difference is `g +` in the priority.
:::end

:::problem hard | Solve the 8-puzzle with A* | state-space search, Manhattan heuristic
States are tuples of 9 tiles (0 = blank). Find the minimum number of moves from `(1, 2, 3, 4, 0, 6, 7, 5, 8)` to `(1, 2, 3, 4, 5, 6, 7, 8, 0)` using the sum of Manhattan distances as h.
:::solution
```python
import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
POS = {t: divmod(i, 3) for i, t in enumerate(GOAL)}

def h(s):                                     # sum of Manhattan distances of the tiles (not the blank)
    return sum(abs(r - POS[t][0]) + abs(c - POS[t][1]) for i, t in enumerate(s) if t for r, c in [divmod(i, 3)])

def neighbours(s):
    z = s.index(0); r, c = divmod(z, 3)
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= r + dr < 3 and 0 <= c + dc < 3:
            j = (r + dr) * 3 + c + dc
            t = list(s); t[z], t[j] = t[j], t[z]
            yield tuple(t)

def solve(start):
    q, best = [(h(start), 0, start)], {start: 0}
    while q:
        f, g, s = heapq.heappop(q)
        if s == GOAL:
            return g
        for n in neighbours(s):
            if g + 1 < best.get(n, 99):
                best[n] = g + 1
                heapq.heappush(q, (g + 1 + h(n), g + 1, n))

print("moves:", solve((1, 2, 3, 4, 0, 6, 7, 5, 8)))
```
:::explain
Here the "graph" isn't given: **states are generated on the fly** by sliding the blank. Each move costs 1, and h = total Manhattan distance of the tiles is admissible (each tile needs at least that many moves), so the answer is optimal: **2 moves** (move 5 up, then 8 left). The same A* loop solves any problem you can describe with states, moves and a heuristic.
:::end

## ✍️ Write a program

:::program basic | Euclidean and Manhattan heuristics | AI task
Write `euclid(p, q)` and `manhattan(p, q)` for 2-D points given as tuples.
:::starter
```python norun
import math

def euclid(p, q):
    pass

def manhattan(p, q):
    pass

print(euclid((1, 2), (4, 6)), manhattan((1, 2), (4, 6)))   # Expected: 5.0 7
```
:::tests
```python norun
assert euclid((1, 2), (4, 6)) == 5.0 and manhattan((1, 2), (4, 6)) == 7
assert euclid((0, 0), (0, 0)) == 0 and manhattan((3, -1), (-1, 2)) == 7
assert abs(euclid((1, 2), (4, 5)) - 4.242640687) < 1e-6
assert all(euclid(p, q) <= manhattan(p, q) for p in [(0, 0), (2, 5)] for q in [(7, 1), (2, 5)])
```
:::solution
```python
import math

def euclid(p, q):
    return math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)

def manhattan(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])

print(euclid((1, 2), (4, 6)), manhattan((1, 2), (4, 6)))
```
:::explain
Euclidean is the straight line. Manhattan is the "city block" distance, the cost on a 4-way grid. Euclidean ≤ Manhattan always (the last test): the straight line is never longer. That's why Euclidean stays admissible for 8-way movement, where Manhattan can overestimate.
:::complexity
O(1).
:::end

:::program basic | Rebuild the path from parent links | backtracking
`parent` maps each node to the node it was reached from (the start maps to `None`). Return the path from the start to `goal` as a list.
:::starter
```python norun
def build_path(parent, goal):
    pass

print(build_path({"S": None, "A": "S", "B": "A", "G": "B"}, "G"))   # Expected: ['S', 'A', 'B', 'G']
```
:::tests
```python norun
assert build_path({"S": None, "A": "S", "B": "A", "G": "B"}, "G") == ["S", "A", "B", "G"]
assert build_path({"S": None}, "S") == ["S"]
assert build_path({"S": None, "C": "S", "G": "C", "A": "S"}, "G") == ["S", "C", "G"]
```
:::solution
```python
def build_path(parent, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]

print(build_path({"S": None, "A": "S", "B": "A", "G": "B"}, "G"))
```
:::explain
Backtracking walks **goal → start** (each node knows only where it came from), so reverse at the end. The start's parent is `None`, and that's what stops the loop.
:::complexity
O(path length).
:::end

:::program medium | A* on a directed graph | priority queue, heuristic
Write `astar(coords, adj, start, goal)` returning `(path, cost)`, or `(None, None)` if the goal is unreachable. Use the Euclidean heuristic, test the goal on pop, and keep `best_g` so cycles can't loop forever.
:::starter
```python norun
import heapq, math

def astar(coords, adj, start, goal):
    pass

coords = {"S": (1, 2), "A": (2, 2), "G": (4, 5)}
adj = {"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}
print(astar(coords, adj, "S", "G"))      # Expected: (['S', 'A', 'G'], 2)
```
:::tests
```python norun
c2 = {"S": (1, 2), "A": (2, 2), "G": (4, 5)}
a2 = {"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}
assert astar(c2, a2, "S", "G") == (["S", "A", "G"], 2)
c1 = {"S": (6, 0), "A": (6, 0), "B": (1, 0), "C": (2, 0), "D": (1, 0), "G": (0, 0)}
a1 = {"S": [("A", 1), ("C", 2), ("D", 4)], "A": [("B", 2)], "B": [("A", 2), ("G", 1)], "C": [("S", 2), ("G", 4)], "D": [("G", 4)], "G": []}
assert astar(c1, a1, "S", "G") == (["S", "C", "G"], 6)
assert astar({"S": (0, 0), "A": (1, 0), "G": (3, 0)}, {"S": [("A", 1)], "A": [("S", 1)], "G": []}, "S", "G") == (None, None)
assert astar(c2, a2, "G", "G") == (["G"], 0)
c4 = {"S": (0, 0), "A": (2, 2), "B": (3, 0), "C": (5, 3), "D": (6, 0), "E": (8, 2), "G": (10, 0)}
a4 = {"S": [("A", 3), ("B", 3)], "A": [("C", 3)], "B": [("C", 4), ("D", 3)], "C": [("E", 3), ("G", 7)], "D": [("E", 4), ("G", 6)], "E": [("G", 3)], "G": []}
assert astar(c4, a4, "S", "G")[1] == 12
```
:::hint
Push tuples `(f, counter, g, node, path_so_far)`. Pop; if it's the goal, return; skip it if `g > best_g[node]`; otherwise push each neighbour whose new g beats `best_g`.
:::solution
```python
import heapq, math, itertools

def astar(coords, adj, start, goal):
    h = lambda n: math.dist(coords[n], coords[goal])
    tie = itertools.count()
    q = [(h(start), next(tie), 0, start, [start])]
    best_g = {start: 0}
    while q:
        f, _, g, node, path = heapq.heappop(q)
        if node == goal:
            return path, g
        if g > best_g[node]:
            continue
        for m, c in adj[node]:
            g2 = g + c
            if g2 < best_g.get(m, math.inf):
                best_g[m] = g2
                heapq.heappush(q, (g2 + h(m), next(tie), g2, m, path + [m]))
    return None, None

coords = {"S": (1, 2), "A": (2, 2), "G": (4, 5)}
adj = {"S": [("A", 1), ("G", 10)], "A": [("G", 1)], "G": []}
print(astar(coords, adj, "S", "G"))
```
:::explain
This is the assignment's algorithm in 15 lines. Carrying `path` in the tuple replaces the parent pointers. That's simpler, at the cost of copying lists (fine for small graphs). The tests include **both assignment samples**, an unreachable goal with a cycle, start = goal, and a graph with an admissible heuristic where the answer must be optimal (12).
:::complexity
O(E log E) with best_g pruning.
:::end

:::program hard | Shortest path in a binary matrix | LeetCode 1091 | https://leetcode.com/problems/shortest-path-in-binary-matrix/
Given an n×n grid of 0 (open) and 1 (blocked), return the number of cells in the shortest **8-directional** path from the top-left to the bottom-right, or −1. Solve it with A*, using the **Chebyshev** distance `max(|dr|, |dc|)` as h: it's admissible when diagonal moves cost the same as straight ones.
:::starter
```python norun
import heapq

def shortest_path_binary_matrix(grid):
    pass

print(shortest_path_binary_matrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]))   # Expected: 4
```
:::tests
```python norun
assert shortest_path_binary_matrix([[0, 1], [1, 0]]) == 2
assert shortest_path_binary_matrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]) == 4
assert shortest_path_binary_matrix([[1, 0, 0], [1, 1, 0], [1, 1, 0]]) == -1
assert shortest_path_binary_matrix([[0]]) == 1
assert shortest_path_binary_matrix([[0, 0, 0], [0, 1, 0], [0, 0, 1]]) == -1
import random
random.seed(5)
g = [[0 if random.random() > 0.3 else 1 for _ in range(12)] for _ in range(12)]; g[0][0] = g[11][11] = 0
from collections import deque
def bfs(gr):
    n = len(gr); d = {(0, 0): 1}; q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and not gr[nr][nc] and (nr, nc) not in d:
                    d[(nr, nc)] = d[(r, c)] + 1; q.append((nr, nc))
    return d.get((n - 1, n - 1), -1)
assert shortest_path_binary_matrix(g) == bfs(g)
```
:::solution
```python
import heapq

def shortest_path_binary_matrix(grid):
    n = len(grid)
    if grid[0][0] or grid[n - 1][n - 1]:
        return -1
    h = lambda r, c: max(n - 1 - r, n - 1 - c)          # Chebyshev: diagonal steps count as 1
    q = [(1 + h(0, 0), 1, 0, 0)]                         # (f, g = cells so far, r, c)
    best = {(0, 0): 1}
    while q:
        f, g, r, c = heapq.heappop(q)
        if (r, c) == (n - 1, n - 1):
            return g
        if g > best[(r, c)]:
            continue
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (dr or dc) and 0 <= nr < n and 0 <= nc < n and not grid[nr][nc]:
                    if g + 1 < best.get((nr, nc), n * n + 1):
                        best[(nr, nc)] = g + 1
                        heapq.heappush(q, (g + 1 + h(nr, nc), g + 1, nr, nc))
    return -1

print(shortest_path_binary_matrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]))
```
:::explain
With 8-way moves that all cost 1, the fewest steps to the corner is **max(|dr|, |dc|)**: move diagonally until one coordinate matches, then straight. That makes Chebyshev distance the exact cost with no walls, so it's admissible, and A* returns the same answer as BFS (the random test checks that) while exploring fewer cells on open grids. Note that g counts **cells**, so the start is 1.
:::complexity
O(n² log n) time, O(n²) space.
:::end
