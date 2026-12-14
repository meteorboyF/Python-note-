## Pseudocode practice

:::problem basic | Write A* pseudocode from memory | pseudocode
Without looking, write the A* pseudocode for finding a path from `start` to `goal` with a heuristic `h`. Include how the path is printed.
:::answer
See section 1. A full-mark answer has a priority queue by f, the start state with g = 0 and f = h(start), pop the minimum, the goal test on pop, the child's g = parent's g + cost and f = g + h(child), a parent link, and the path printed by following parents back to the start (then reversed).
:::end

:::problem medium | Find the 4 errors in this pseudocode | pseudocode, error finding
```text
A*(start, goal):
    Q ← empty FIFO queue
    insert State(start, g = 0, f = 0) into Q
    while Q is not empty:
        curr ← extract_min(Q)
        for each neighbour M of curr.node:
            if M == goal: print path; return
            g ← cost(curr.node, M)
            f ← g + h(M)
            insert State(M, g, f, parent = curr) into Q
```
:::answer
1. **Line 2:** a FIFO queue gives BFS. A* needs a **min priority queue ordered by f**.
2. **Line 3:** the start's f must be **g + h(start) = h(start)**, not 0.
3. **Line 7:** the goal test is done when a child is **pushed**. It must happen when a state is **popped** (`if curr.node == goal` right after `extract_min`), or a cheaper path may be missed.
4. **Line 8:** g must **accumulate**: `g ← curr.g + cost(curr.node, M)`.
:::end

:::problem medium | Fill in the blanks | pseudocode
```text
while minQ is not empty:
    curr ← ______(minQ)
    if ______ == goal: print path and ______; return
    for each neighbour M of curr.node:
        g ← ______ + cost(curr.node, M)
        f ← ______
        insert State(M, g, f, parent = ______) into minQ
```
:::answer
`extract_min` · `curr.node` · `curr.g` · `curr.g` · `g + heuristic(M)` · `curr`
:::end

:::problem hard | Turn A* into UCS and into Greedy | pseudocode
Which single line of the pseudocode changes to get Uniform Cost Search, and which to get Greedy best-first search?
:::answer
Only the **f line** changes. UCS: `f ← g` (h = 0). Greedy: `f ← h(M)` (ignore g). Everything else, including the priority queue and the goal test on pop, stays the same.
:::end

## Short theory questions (2–3 marks each)

:::problem basic | Why is the goal tested when it's popped, not when it's pushed? | theory
:::answer
When the goal is pushed there may still be a state in the fringe with a smaller f that leads to a cheaper path. Only when the goal has the **smallest f in the fringe** (with an admissible h) is no cheaper path possible. Example: in simulation 2, G is pushed first via A with f = 11, but the cheaper path through B is found later.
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
