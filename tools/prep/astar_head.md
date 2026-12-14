# ⭐ A* simulation & pseudocode

What the exam can ask about A*: **write the pseudocode**, **simulate it on a graph** (fringe after each step, path, cost), and **short theory** (admissible, consistent, optimal). This page drills all three. The full theory chapter is [A* Search](#/t/astar).

## 1. The pseudocode to memorise

This is your course's version (the one from Offline 01). Learn it line by line:

```text
A*(start, goal):
    minQ ← empty min priority queue ordered by f
    g ← 0
    h ← heuristic(start)
    f ← g + h
    insert State(start, g, f, parent = None) into minQ
    while minQ is not empty:
        curr ← extract_min(minQ)                 # smallest f
        if curr.node == goal:
            print the path (follow parent links back) and curr.g
            return
        for each neighbour M of curr.node:
            g ← curr.g + cost(curr.node, M)
            h ← heuristic(M)
            f ← g + h
            insert State(M, g, f, parent = curr) into minQ
    return failure                               # no path
```

The standard textbook version keeps an **explored (closed) set**, so each node is expanded at most once:

```text
A*-GRAPH-SEARCH(start, goal):
    frontier ← priority queue with start, f = h(start)
    explored ← empty set
    loop:
        if frontier is empty: return failure
        n ← pop the lowest-f node from frontier
        if n is goal: return solution(n)
        add n to explored
        for each child m of n:
            g(m) ← g(n) + c(n, m)
            if m is not in explored and not in frontier:      insert m with f = g(m) + h(m)
            else if m is in frontier with a higher g:         replace it with this cheaper one
```

:::tip The 5 things markers look for in your pseudocode
1. A **priority queue ordered by f = g + h**.
2. The start state has **g = 0** and **f = h(start)**.
3. **Pop the smallest f**.
4. The **goal test happens when a node is popped**, not when it's pushed.
5. Each child gets **g = parent's g + edge cost** and **f = g + h(child)**, and remembers its **parent** so the path can be rebuilt.
:::

## 2. Definitions in one table

| Term | One-line answer |
|---|---|
| g(n) | Actual cost of the path from the start to n. |
| h(n) | Estimated cost from n to the goal (the heuristic). |
| f(n) | g(n) + h(n): the estimated cost of the cheapest solution through n. |
| Fringe / frontier / open list | The states waiting to be expanded (the priority queue). |
| Expand | Pop a state and generate its children. |
| Admissible | h(n) ≤ h\*(n) for every n: it **never overestimates**. ⇒ A* (tree search) is optimal. |
| Consistent (monotone) | h(n) ≤ c(n, m) + h(m) for every edge, and h(goal) = 0. ⇒ A* with an explored set is optimal. Consistent ⇒ admissible. |
| Complete | Finds a solution whenever one exists (A* is, with positive costs and finite branching). |
| Optimal | Returns the lowest-cost solution. |
| UCS | A* with h = 0 (f = g). |
| Greedy best-first | f = h only. Fast, not optimal. |

## 3. How to lay out a simulation answer

Write one row per **pop**. In each row list **every** state in the fringe with its g + h = f, sorted by f, and mark the one you'll pop next. Keep the path with each state (a subscript like C<sub>SAC</sub> is enough) so you can read the final path off the goal state.

| Step | Pop | Fringe after the step |
|---|---|---|
| 0 | – | S 0+7=7 |
| 1 | S (f=7) | A<sub>SA</sub> 1+6=7, B<sub>SB</sub> 4+2=6 → sorted: **B 6**, A 7 |
| … | … | … |

:::trap Points students lose
- Stopping when the goal is **pushed**: you must keep going until it's **popped**.
- Forgetting a state is still in the fringe: a state stays until it's popped.
- Adding h twice: g accumulates **edge costs only**; h is added fresh for each state.
- Not stating the **tie-break rule** you used (say "alphabetical" if the question doesn't give one).
- Giving the path without its **cost**.
:::
