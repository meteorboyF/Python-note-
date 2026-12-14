# ⭐ A* simulation & pseudocode

What the exam can ask about A*: **write the pseudocode**, **simulate it on a graph** (fringe after each step, path, cost), and **short theory** (admissible, consistent, optimal). This page drills all three. The full theory chapter is [A* Search](#/t/astar).

## 1. The pseudocode to memorise

Your Lab 3 slide gives a 36-line version (OPEN set, CLOSED set, `parent` array, and a separate ReconstructPath procedure). Here is the **same algorithm in 18 short lines**. Every step of the slide is still there, so this is the one to write in the exam:

```text
A*(start, goal):
    OPEN ← {start};  CLOSED ← ∅
    g(start) ← 0;  f(start) ← h(start);  parent(start) ← null
    while OPEN ≠ ∅:
        cur ← node in OPEN with the lowest f
        if cur = goal: return PATH(cur)
        move cur from OPEN to CLOSED
        for each neighbour n of cur:
            if n ∈ CLOSED or n is an obstacle: continue
            t ← g(cur) + cost(cur, n)
            if n ∉ OPEN or t < g(n):
                parent(n) ← cur;  g(n) ← t;  f(n) ← t + h(n)
                add n to OPEN (if it isn't already there)
    return "No path found"

PATH(cur):
    path ← []
    while cur ≠ null:  put cur at the front of path;  cur ← parent(cur)
    return path
```

How it maps onto the slide's 36 lines:

| Slide lines | Short version | What it does |
|---|---|---|
| 1–5 | lines 2–3 | OPEN = {start}, CLOSED = ∅, g(start) = 0, f(start) = h(start), parent(start) = null |
| 6–7 | lines 4–5 | loop while OPEN isn't empty, and pick the lowest f |
| 8–10 | line 6 | goal test **when the node is selected** |
| 11–12 | line 7 | remove from OPEN, add to CLOSED |
| 13–16 | lines 8–9 | skip neighbours that are CLOSED or obstacles |
| 17 | line 10 | tentative g |
| 18–25 | lines 11–13 | new node **or a cheaper path** → set parent, g, f and put it in OPEN |
| 28 | line 14 | OPEN empty → no path |
| 29–36 | lines 16–19 | ReconstructPath: follow the parents back, prepending each node |

:::tip The 6 things markers look for
1. **OPEN** (to explore) and **CLOSED** (already expanded) sets.
2. Start: **g = 0, f = h(start)**, parent = null.
3. Pick the node in OPEN with the **lowest f**.
4. **Goal test when a node is selected** (not when it's added).
5. Each neighbour gets **tentative g = g(cur) + cost**. If it's new or cheaper, **update parent, g and f = g + h**.
6. **Rebuild the path** by following parents back from the goal.
:::

:::note Your Offline 01 version is different
The assignment's pseudocode has **no CLOSED set**: it pushes a new state for **every** neighbour, and each state carries its own parent. The idea is the same (pop the lowest f, goal test on pop). Write the **lab version above** if the question is about the lab slide or doesn't say. Simulation 5 shows a graph where the two versions give different answers.
:::

## 2. Definitions in one table

| Term | One-line answer |
|---|---|
| g(n) | Actual cost of the path from the start to n. |
| h(n) | Estimated cost from n to the goal (the heuristic). |
| f(n) | g(n) + h(n): the estimated cost of the cheapest solution through n. |
| OPEN set (fringe / frontier) | Nodes discovered but not yet expanded. |
| CLOSED set | Nodes already expanded. They're never expanded again. |
| Expand | Pop a state and generate its children. |
| Admissible | h(n) ≤ h\*(n) for every n: it **never overestimates**. ⇒ A* (tree search) is optimal. |
| Consistent (monotone) | h(n) ≤ c(n, m) + h(m) for every edge, and h(goal) = 0. ⇒ A* with an explored set is optimal. Consistent ⇒ admissible. |
| Complete | Finds a solution whenever one exists (A* is, with positive costs and finite branching). |
| Optimal | Returns the lowest-cost solution. |
| UCS | A* with h = 0 (f = g). |
| Greedy best-first | f = h only. Fast, not optimal. |

## 3. How to lay out a simulation answer

Write one row per **step**. Show which node is chosen (lowest f in OPEN), what happens to each neighbour, and then OPEN and CLOSED. For each node in OPEN, write **g + h = f** and its **parent**: you'll read the final path off the parents.

| Step | current | Neighbours | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+5=5 (–) | ∅ |
| 1 | S (f=5) | A: g=1, f=5 (add); B: g=4, f=6 (add) | A: 1+4=5 (S) · B: 4+2=6 (S) | S |
| … | … | … | … | … |

:::trap Points students lose
- Stopping when the goal is **added to OPEN**: you must keep going until it's **selected** (lowest f).
- Forgetting to **update** a node already in OPEN when a cheaper g is found (change its g, f **and parent**).
- Expanding a node that's already in **CLOSED**: skip it.
- Adding h twice: g accumulates **edge costs only**; h is added fresh for each state.
- Not stating the **tie-break rule** you used (say "alphabetical" if the question doesn't give one).
- Giving the path without its **cost**.
:::
