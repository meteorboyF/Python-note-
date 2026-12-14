# ⭐ A* simulation & pseudocode

What the exam can ask about A*: **write the pseudocode**, **simulate it on a graph** (fringe after each step, path, cost), and **short theory** (admissible, consistent, optimal). This page drills all three. The full theory chapter is [A* Search](#/t/astar).

## 1. The pseudocode to memorise

The short version to write in the exam (12 lines):

```pseudo
A*(start, goal):
    pq ← [(h(start), 0, start, [start])]          # entries are (f, g, node, path)
    best_g ← {start: 0}
    while pq is not empty:
        f, g, cur, path ← pop the entry with the lowest f from pq
        if cur = goal: return path, g
        for each neighbour n of cur:
            new_g ← g + cost(cur, n)
            if n is not an obstacle and new_g < best_g.get(n, ∞):
                best_g[n] ← new_g
                push (new_g + h(n), new_g, n, path + [n]) to pq
    return "No path"
```

The same pseudocode with a comment on every line (study this one, write the clean one):

```pseudo
# find the cheapest path from start to goal
A*(start, goal):
    # priority queue; each entry = (f, g, node, path so far)
    #   start: g = 0, so f = 0 + h(start); path = [start]
    pq ← [(h(start), 0, start, [start])]
    # cheapest known cost to reach each node (start costs 0)
    best_g ← {start: 0}
    # keep going while something is left to explore
    while pq is not empty:
        # take the most promising entry (smallest f = g + h)
        f, g, cur, path ← pop lowest f from pq
        # goal test ON POP: nothing left in pq can be cheaper
        if cur = goal: return path, g
        # expand cur: look at every edge cur → n
        for each neighbour n of cur:
            # cost of reaching n through cur (g only adds edge costs)
            new_g ← g + cost(cur, n)
            # walls / blocked cells are never entered
            if n is not an obstacle
               # only if this path to n is CHEAPER than any found so far
               and new_g < best_g.get(n, ∞):
                # remember the new cheapest cost to n
                best_g[n] ← new_g
                # f = g + h: priority of the new entry
                push (new_g + h(n), new_g,
                      # the path is extended by n (replaces the parent pointer)
                      n, path + [n]) to pq
    # queue empty and the goal was never popped
    return "No path"
```

Optional extra line, right after the pop: `if g > best_g[cur]: continue`. It skips old, more expensive copies of a node that are still in the queue. The answer is the same either way, but it saves work.

How each line does the job of the slide's longer version:

| This version | The slide's version (Lab 3) | Why it's equivalent |
|---|---|---|
| `pq` (a min priority queue) | OPEN set + "choose current with the lowest f" | the pop always gives the lowest f |
| `(h(start), 0, start, [start])` | g(start) = 0, f(start) = h(start), parent(start) = null | the start entry carries f, g and the path so far |
| `if cur = goal: return path, g` | goal test, then ReconstructPath | the path travels with each entry, so there's nothing to rebuild |
| `best_g` and `new_g < best_g[n]` | CLOSED set + "if n ∉ OPEN or tentative_g < g(n)" | a node is only pushed again for a **cheaper** path |
| `path + [n]` | `parent[n] = current` | the path is stored directly instead of parent links |
| `return "No path"` | `return "No path found"` | the queue ran empty |

:::tip The 6 things markers look for
1. A **priority queue ordered by f = g + h**.
2. The start: **g = 0, f = h(start)**.
3. **Pop the lowest f**.
4. The **goal test when an entry is popped** (not when it's pushed).
5. For each neighbour: **new_g = g + cost**, and only if it's **cheaper** than the best known, record it and push it with **f = new_g + h(n)**.
6. Return the **path and its cost**, or "No path".
:::

:::note The slide's version (Lab 3), in its own words
If the question asks for the slide's version, or uses the words OPEN, CLOSED and parent, write it this way. It's the same algorithm:

```pseudo
OPEN ← {start}; CLOSED ← ∅; g(start) ← 0; f(start) ← h(start); parent(start) ← null
while OPEN ≠ ∅:
    cur ← node in OPEN with the lowest f
    if cur = goal: return the path (follow parent back from cur)
    move cur from OPEN to CLOSED
    for each neighbour n of cur:
        if n ∈ CLOSED or n is an obstacle: continue
        t ← g(cur) + cost(cur, n)
        if n ∉ OPEN or t < g(n):  parent(n) ← cur; g(n) ← t; f(n) ← t + h(n); add n to OPEN
return "No path found"
```

One difference: the slide version never takes a node back out of CLOSED, so with an admissible but **inconsistent** h it can miss the cheapest path. The short version above can expand a node again when a cheaper path turns up. Simulation 5 shows this (cost 7 vs 9).
:::

## 2. Definitions in one table

| Term | One-line answer |
|---|---|
| g(n) | Actual cost of the path from the start to n. |
| h(n) | Estimated cost from n to the goal (the heuristic). |
| f(n) | g(n) + h(n): the estimated cost of the cheapest solution through n. |
| Priority queue (OPEN / fringe / frontier) | Entries discovered but not yet expanded, ordered by f. |
| best_g (≈ CLOSED set) | The cheapest g found so far for each node. A node is only pushed again for a cheaper path. |
| Expand | Pop a state and generate its children. |
| Admissible | h(n) ≤ h\*(n) for every n: it **never overestimates**. ⇒ A* (tree search) is optimal. |
| Consistent (monotone) | h(n) ≤ c(n, m) + h(m) for every edge, and h(goal) = 0. ⇒ A* with an explored set is optimal. Consistent ⇒ admissible. |
| Complete | Finds a solution whenever one exists (A* is, with positive costs and finite branching). |
| Optimal | Returns the lowest-cost solution. |
| UCS | A* with h = 0 (f = g). |
| Greedy best-first | f = h only. Fast, not optimal. |

## 3. How to lay out a simulation answer

Write one row per **pop**. Show the entry popped, what happens to each neighbour (pushed, or skipped because it isn't cheaper than best_g), the queue sorted by f, and best_g. Keep each entry's path (a subscript like C<sub>SAC</sub>): the goal's path is the answer.

| Step | Pop (lowest f) | Neighbours | pq after: node<sub>path</sub> g+h=f | best_g |
|---|---|---|---|---|
| 0 | – | – | S<sub>S</sub> 0+5=5 | S:0 |
| 1 | S (f=5, g=0) | push A (1+4=5); push B (4+2=6) | A<sub>SA</sub> 1+4=5 · B<sub>SB</sub> 4+2=6 | S:0 A:1 B:4 |
| … | … | … | … | … |

:::trap Points students lose
- Stopping when the goal is **pushed**: you must keep going until it's **popped** (lowest f).
- Pushing a neighbour whose new g is **not cheaper** than best_g: skip it.
- Forgetting to update **best_g** when you push a cheaper path.
- Adding h twice: g accumulates **edge costs only**; h is added fresh for each state.
- Not stating the **tie-break rule** you used (say "alphabetical" if the question doesn't give one).
- Giving the path without its **cost**.
:::
