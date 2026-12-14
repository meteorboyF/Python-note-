## Pseudocode practice

:::problem basic | Write A* pseudocode from memory | pseudocode
Without looking, write the A* pseudocode for finding a path from `start` to `goal` with a heuristic `h`. Include how the path is printed.
:::answer
See section 1. A full-mark answer has a priority queue by f, the start state with g = 0 and f = h(start), pop the minimum, the goal test on pop, the child's g = parent's g + cost and f = g + h(child), a parent link, and the path printed by following parents back to the start (then reversed).
:::end

:::problem medium | Find the 4 errors in this pseudocode | pseudocode, error finding
```pseudo
A*(start, goal):
    pq ← [(0, 0, start, [start])]
    best_g ← {start: 0}
    while pq is not empty:
        f, g, cur, path ← pop the entry with the highest f from pq
        for each neighbour n of cur:
            if n = goal: return path + [n]
            new_g ← cost(cur, n)
            if new_g < best_g.get(n, ∞):
                best_g[n] ← new_g
                push (new_g + h(n), new_g, n, path + [n]) to pq
```
:::answer
1. **Line 2:** the start's f must be **h(start)**, not 0: `(h(start), 0, start, [start])`.
2. **Line 5:** pop the **lowest** f, not the highest.
3. **Line 7:** the goal test happens when a neighbour is *seen*. It must happen when an entry is **popped**: `if cur = goal: return path, g` right after the pop. Otherwise a cheaper path to the goal can be missed. (It also returns no cost.)
4. **Line 8:** g must **accumulate**: `new_g ← g + cost(cur, n)`.

Also missing: `return "No path"` after the loop, and the obstacle check.
:::end

:::problem medium | Fill in the blanks | pseudocode
```pseudo
pq ← [(______, 0, start, [start])]
best_g ← {start: ______}
while pq is not empty:
    f, g, cur, path ← pop the entry with the ______ f
    if cur = goal: return ______, ______
    for each neighbour n of cur:
        new_g ← ______ + cost(cur, n)
        if new_g < best_g.get(n, ______):
            best_g[n] ← ______
            push (______, new_g, n, path + [n]) to pq
return "No path"
```
:::answer
`h(start)` · `0` · `lowest` · `path`, `g` · `g` · `∞` · `new_g` · `new_g + h(n)`
:::end

:::problem hard | Turn A* into UCS (Dijkstra) and into Greedy | pseudocode
Which single line of the pseudocode changes to get Uniform Cost Search, and which to get Greedy best-first search?
:::answer
Only the **priority** changes: the f value pushed with each entry. UCS / Dijkstra: push with `f = new_g` (h = 0, as on the slide "A* is Dijkstra's algorithm with a heuristic"). Greedy: push with `f = h(n)` (ignore g). Everything else, including the goal test on pop, stays the same.
:::end

## Short theory questions (2–3 marks each)


:::problem basic | Why is the goal tested when it's popped, not when it's pushed? | theory
:::answer
When the goal is first pushed there may still be an entry with a smaller f that leads to a cheaper path. Only when the goal has the **lowest f in the queue** (with an admissible h) is no cheaper path possible. Example: in simulation 2, G is pushed via A with f = 11, but the cheaper G via D (f = 6) is pushed later and popped first.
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
