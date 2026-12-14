## Pseudocode practice

:::problem basic | Write A* pseudocode from memory | pseudocode
Without looking, write the A* pseudocode for finding a path from `start` to `goal` with a heuristic `h`. Include how the path is printed.
:::answer
See section 1. A full-mark answer has a priority queue by f, the start state with g = 0 and f = h(start), pop the minimum, the goal test on pop, the child's g = parent's g + cost and f = g + h(child), a parent link, and the path printed by following parents back to the start (then reversed).
:::end

:::problem medium | Find the 4 errors in this pseudocode | pseudocode, error finding
```text
A*(start, goal):
    OPEN ← {start};  CLOSED ← ∅
    g(start) ← 0;  f(start) ← 0
    while OPEN ≠ ∅:
        cur ← node in OPEN with the highest f
        move cur from OPEN to CLOSED
        for each neighbour n of cur:
            if n = goal: return PATH(n)
            t ← cost(cur, n)
            if n ∉ OPEN or t < g(n):
                parent(n) ← cur;  g(n) ← t;  f(n) ← t + h(n);  add n to OPEN
```
:::answer
1. **Line 3:** f(start) must be **h(start)** (g = 0, so f = 0 + h). Parent(start) ← null is missing too.
2. **Line 5:** choose the **lowest** f, not the highest.
3. **Line 8:** the goal test is done when a neighbour is *seen*. It must happen when `cur` is **selected** (`if cur = goal: return PATH(cur)` before moving it to CLOSED), or a cheaper path can be missed. The `if n ∈ CLOSED: continue` check is also missing.
4. **Line 9:** g must **accumulate**: `t ← g(cur) + cost(cur, n)`.
:::end

:::problem medium | Fill in the blanks | pseudocode
```text
while OPEN ≠ ∅:
    cur ← node in OPEN with the ______ f
    if cur = goal: return ______(cur)
    move cur from ______ to ______
    for each neighbour n of cur:
        if n ∈ ______: continue
        t ← ______ + cost(cur, n)
        if n ∉ OPEN or t < ______:
            parent(n) ← ______;  g(n) ← t;  f(n) ← ______
```
:::answer
`lowest` · `PATH` · `OPEN` · `CLOSED` · `CLOSED` · `g(cur)` · `g(n)` · `cur` · `t + h(n)`
:::end

:::problem hard | Turn A* into UCS (Dijkstra) and into Greedy | pseudocode
Which single line of the pseudocode changes to get Uniform Cost Search, and which to get Greedy best-first search?
:::answer
Only the **f line** changes. UCS / Dijkstra: `f(n) ← g(n)` (h = 0, as on the slide "A* is Dijkstra's algorithm with a heuristic"). Greedy: `f(n) ← h(n)` (ignore g). Everything else, including the goal test on selection, stays the same.
:::end

## Short theory questions (2–3 marks each)


:::problem basic | Why is the goal tested when it's popped, not when it's pushed? | theory
:::answer
When the goal is first added to OPEN there may still be a node in OPEN with a smaller f that leads to a cheaper path. Only when the goal has the **lowest f in OPEN** (with an admissible h) is no cheaper path possible. Example: in simulation 2, G enters OPEN via A with g = 11, and is later updated to g = 6 through D before it's selected.
:::end

:::problem basic | What does it mean for h to be admissible? Give an example. | theory
:::answer
h never overestimates the true cheapest cost to the goal: h(n) ≤ h\*(n) for every n. The straight-line distance on a road map is admissible, because no road is shorter than a straight line. h = 0 is admissible too (but useless: A* becomes UCS).
:::end

:::problem medium | Admissible vs consistent | theory
Define both, and say which one implies the other.
:::answer
**Admissible:** h(n) ≤ h\*(n). **Consistent:** h(n) ≤ c(n, m) + h(m) for every edge n → m (the triangle inequality), with h(goal) = 0. **Consistent ⇒ admissible**, but not the other way round (simulation 5 is admissible but not consistent). Admissible is enough for tree-search A*, and graph-search A* with an explored set needs consistency.
:::end

:::problem medium | When is A* optimal? When is it complete? | theory
:::answer
**Optimal** if h is admissible (tree search) or consistent (graph search with an explored set). **Complete** if every edge cost is at least some ε > 0 and the branching factor is finite: then there are only finitely many states with f ≤ C\*.
:::end

:::problem medium | Compare A*, UCS and Greedy | theory
Which is optimal? Which usually expands the fewest nodes?
:::answer
UCS (f = g) is optimal but expands in every direction. Greedy (f = h) is fast and often expands the fewest nodes, but it's **not optimal** (and incomplete on some graphs with loops). A* (f = g + h) is optimal with an admissible h, and expands fewer nodes than UCS. The better h is (closer to h\* without exceeding it), the fewer nodes it expands.
:::end

:::problem hard | If h₁ and h₂ are both admissible, is max(h₁, h₂) admissible? Is h₁ + h₂? | theory
:::answer
**max(h₁, h₂)** is admissible: each is ≤ h\*, so their maximum is ≤ h\* too, and it **dominates** both, so it's the better heuristic. **h₁ + h₂** is generally **not** admissible: it can exceed h\* (for example if both equal h\*, the sum is 2h\*).
:::end

:::problem hard | What is A*'s time and space complexity? What's its main weakness? | theory
:::answer
Worst case O(b^d) time and space (b = branching factor, d = solution depth), like BFS. A good heuristic reduces the effective branching factor a lot. The main weakness is **memory**: every generated state is kept in the fringe. IDA\* and SMA\* address that.
:::end
