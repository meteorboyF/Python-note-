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

## Simulation practice (answers computed by the pseudocode)

Each problem gives a directed graph and an h table. **Do it on paper first**, then open **👣 Full simulation**. The graph visualiser under each problem is preloaded with that graph (h values given in the 4th column), so you can replay the search one pop at a time.

:::problem basic | Simulation 1 · Warm-up | A* simulation
A small graph where the heuristic is admissible and consistent.

Directed edges (from → to: cost): S→A: 1, S→B: 4, A→B: 2, A→C: 5, B→C: 2, C→G: 3

| node | S | A | B | C | G |
|---|---|---|---|---|---|
| h | 5 | 4 | 2 | 1 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+5=5 (–) | ∅ |
| 1 | **S** (f=5) | A: g = 0+1 = 1, f = 5 (new: add to OPEN); B: g = 0+4 = 4, f = 6 (new: add to OPEN) | A: 1+4=5 (S) · B: 4+2=6 (S) | S |
| 2 | **A** (f=5) | B: g = 1+2 = 3, f = 5 (cheaper than 4 via S: **update**); C: g = 1+5 = 6, f = 7 (new: add to OPEN) | B: 3+2=5 (A) · C: 6+1=7 (A) | S, A |
| 3 | **B** (f=5) | C: g = 3+2 = 5, f = 6 (cheaper than 6 via A: **update**) | C: 5+1=6 (B) | S, A, B |
| 4 | **C** (f=6) | G: g = 5+3 = 8, f = 8 (new: add to OPEN) | G: 8+0=8 (C) | S, A, B, C |
| 5 | **G** (f=8) | 🏁 current = goal: **stop** and rebuild the path | ∅ | S, A, B, C |

**Path (follow the parents back from G): S → A → B → C → G, cost 8.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | B | C | G |
|---|---|---|---|---|---|
| h | 5 | 4 | 2 | 1 | 0 |
| h\* | 8 | 7 | 5 | 3 | 0 |

- ✅ **Admissible:** h(n) ≤ h\*(n) for every node.
- ✅ **Consistent:** h(n) ≤ c(n, m) + h(m) on every edge.
- ✅ **Optimal:** the cheapest path costs 8, the same as A*'s answer.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+5=5 |
| 1 | **S** (S, f=5) | A(5), B(6) | A<sub>SA</sub> 1+4=5, B<sub>SB</sub> 4+2=6 |
| 2 | **A** (S→A, f=5) | B(5), C(7) | B<sub>SAB</sub> 3+2=5, B<sub>SB</sub> 4+2=6, C<sub>SAC</sub> 6+1=7 |
| 3 | **B** (S→A→B, f=5) | C(6) | B<sub>SB</sub> 4+2=6, C<sub>SABC</sub> 5+1=6, C<sub>SAC</sub> 6+1=7 |
| 4 | **B** (S→B, f=6) | C(7) | C<sub>SABC</sub> 5+1=6, C<sub>SAC</sub> 6+1=7, C<sub>SBC</sub> 6+1=7 |
| 5 | **C** (S→A→B→C, f=6) | G(8) | C<sub>SAC</sub> 6+1=7, C<sub>SBC</sub> 6+1=7, G<sub>SABCG</sub> 8+0=8 |
| 6 | **C** (S→A→C, f=7) | G(9) | C<sub>SBC</sub> 6+1=7, G<sub>SABCG</sub> 8+0=8, G<sub>SACG</sub> 9+0=9 |
| 7 | **C** (S→B→C, f=7) | G(9) | G<sub>SABCG</sub> 8+0=8, G<sub>SACG</sub> 9+0=9, G<sub>SBCG</sub> 9+0=9 |
| 8 | **G** (S→A→B→C→G, f=8) | 🏁 goal popped: **stop** | G<sub>SACG</sub> 9+0=9, G<sub>SBCG</sub> 9+0=9 |

Path: S → A → B → C → G, cost 8. Same answer as the lab version.
</details>
:::end

:::widget astar-graph
5
S 0 2 5
A 2 4 4
B 2 0 2
C 4 2 1
G 6 2 0
6
S A 1
S B 4
A B 2
A C 5
B C 2
C G 3
S
G
:::

:::problem basic | Simulation 2 · Two routes to the goal | A* simulation
The goal is pushed twice: watch why A* waits before stopping.

Directed edges (from → to: cost): S→A: 2, S→B: 1, A→G: 9, B→D: 2, D→G: 3

| node | S | A | B | D | G |
|---|---|---|---|---|---|
| h | 3 | 1 | 4 | 3 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+3=3 (–) | ∅ |
| 1 | **S** (f=3) | A: g = 0+2 = 2, f = 3 (new: add to OPEN); B: g = 0+1 = 1, f = 5 (new: add to OPEN) | A: 2+1=3 (S) · B: 1+4=5 (S) | S |
| 2 | **A** (f=3) | G: g = 2+9 = 11, f = 11 (new: add to OPEN) | B: 1+4=5 (S) · G: 11+0=11 (A) | S, A |
| 3 | **B** (f=5) | D: g = 1+2 = 3, f = 6 (new: add to OPEN) | D: 3+3=6 (B) · G: 11+0=11 (A) | S, A, B |
| 4 | **D** (f=6) | G: g = 3+3 = 6, f = 6 (cheaper than 11 via A: **update**) | G: 6+0=6 (D) | S, A, B, D |
| 5 | **G** (f=6) | 🏁 current = goal: **stop** and rebuild the path | ∅ | S, A, B, D |

**Path (follow the parents back from G): S → B → D → G, cost 6.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | B | D | G |
|---|---|---|---|---|---|
| h | 3 | 1 | 4 | 3 | 0 |
| h\* | 6 | 9 | 5 | 3 | 0 |

- ✅ **Admissible:** h(n) ≤ h\*(n) for every node.
- ✅ **Consistent:** h(n) ≤ c(n, m) + h(m) on every edge.
- ✅ **Optimal:** the cheapest path costs 6, the same as A*'s answer.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+3=3 |
| 1 | **S** (S, f=3) | A(3), B(5) | A<sub>SA</sub> 2+1=3, B<sub>SB</sub> 1+4=5 |
| 2 | **A** (S→A, f=3) | G(11) | B<sub>SB</sub> 1+4=5, G<sub>SAG</sub> 11+0=11 |
| 3 | **B** (S→B, f=5) | D(6) | D<sub>SBD</sub> 3+3=6, G<sub>SAG</sub> 11+0=11 |
| 4 | **D** (S→B→D, f=6) | G(6) | G<sub>SBDG</sub> 6+0=6, G<sub>SAG</sub> 11+0=11 |
| 5 | **G** (S→B→D→G, f=6) | 🏁 goal popped: **stop** | G<sub>SAG</sub> 11+0=11 |

Path: S → B → D → G, cost 6. Same answer as the lab version.
</details>
:::end

:::widget astar-graph
5
S 0 2 3
A 2 4 1
B 2 0 4
D 4 0 3
G 6 2 0
5
S A 2
S B 1
A G 9
B D 2
D G 3
S
G
:::

:::problem medium | Simulation 3 · A cheaper path found later | A* simulation
A node is reached again with a smaller g.

Directed edges (from → to: cost): S→A: 1, S→B: 3, A→C: 4, B→C: 1, C→G: 2, A→B: 1

| node | S | A | B | C | G |
|---|---|---|---|---|---|
| h | 5 | 4 | 3 | 2 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+5=5 (–) | ∅ |
| 1 | **S** (f=5) | A: g = 0+1 = 1, f = 5 (new: add to OPEN); B: g = 0+3 = 3, f = 6 (new: add to OPEN) | A: 1+4=5 (S) · B: 3+3=6 (S) | S |
| 2 | **A** (f=5) | C: g = 1+4 = 5, f = 7 (new: add to OPEN); B: g = 1+1 = 2, f = 5 (cheaper than 3 via S: **update**) | B: 2+3=5 (A) · C: 5+2=7 (A) | S, A |
| 3 | **B** (f=5) | C: g = 2+1 = 3, f = 5 (cheaper than 5 via A: **update**) | C: 3+2=5 (B) | S, A, B |
| 4 | **C** (f=5) | G: g = 3+2 = 5, f = 5 (new: add to OPEN) | G: 5+0=5 (C) | S, A, B, C |
| 5 | **G** (f=5) | 🏁 current = goal: **stop** and rebuild the path | ∅ | S, A, B, C |

**Path (follow the parents back from G): S → A → B → C → G, cost 5.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | B | C | G |
|---|---|---|---|---|---|
| h | 5 | 4 | 3 | 2 | 0 |
| h\* | 5 | 4 | 3 | 2 | 0 |

- ✅ **Admissible:** h(n) ≤ h\*(n) for every node.
- ✅ **Consistent:** h(n) ≤ c(n, m) + h(m) on every edge.
- ✅ **Optimal:** the cheapest path costs 5, the same as A*'s answer.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+5=5 |
| 1 | **S** (S, f=5) | A(5), B(6) | A<sub>SA</sub> 1+4=5, B<sub>SB</sub> 3+3=6 |
| 2 | **A** (S→A, f=5) | C(7), B(5) | B<sub>SAB</sub> 2+3=5, B<sub>SB</sub> 3+3=6, C<sub>SAC</sub> 5+2=7 |
| 3 | **B** (S→A→B, f=5) | C(5) | C<sub>SABC</sub> 3+2=5, B<sub>SB</sub> 3+3=6, C<sub>SAC</sub> 5+2=7 |
| 4 | **C** (S→A→B→C, f=5) | G(5) | G<sub>SABCG</sub> 5+0=5, B<sub>SB</sub> 3+3=6, C<sub>SAC</sub> 5+2=7 |
| 5 | **G** (S→A→B→C→G, f=5) | 🏁 goal popped: **stop** | B<sub>SB</sub> 3+3=6, C<sub>SAC</sub> 5+2=7 |

Path: S → A → B → C → G, cost 5. Same answer as the lab version.
</details>
:::end

:::widget astar-graph
5
S 0 2 5
A 2 4 4
B 2 0 3
C 4 2 2
G 6 2 0
6
S A 1
S B 3
A C 4
B C 1
C G 2
A B 1
S
G
:::

:::problem medium | Simulation 4 · An inadmissible heuristic | A* simulation
h overestimates at one node, and A* returns a path that is NOT the cheapest.

Directed edges (from → to: cost): S→A: 1, S→B: 2, A→G: 2, B→G: 5

| node | S | A | B | G |
|---|---|---|---|---|
| h | 5 | 9 | 3 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+5=5 (–) | ∅ |
| 1 | **S** (f=5) | A: g = 0+1 = 1, f = 10 (new: add to OPEN); B: g = 0+2 = 2, f = 5 (new: add to OPEN) | B: 2+3=5 (S) · A: 1+9=10 (S) | S |
| 2 | **B** (f=5) | G: g = 2+5 = 7, f = 7 (new: add to OPEN) | G: 7+0=7 (B) · A: 1+9=10 (S) | S, B |
| 3 | **G** (f=7) | 🏁 current = goal: **stop** and rebuild the path | A: 1+9=10 (S) | S, B |

**Path (follow the parents back from G): S → B → G, cost 7.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | B | G |
|---|---|---|---|---|
| h | 5 | 9 | 3 | 0 |
| h\* | 3 | 2 | 5 | 0 |

- ❌ **Not admissible:** h overestimates at S (5 > 3), A (9 > 2).
- ❌ **Not consistent:** h(n) > cost + h(m) on A→G.
- ❌ **Not optimal:** the cheapest path is S → A → G with cost 3, but A* returned cost 7, because the heuristic is not admissible.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+5=5 |
| 1 | **S** (S, f=5) | A(10), B(5) | B<sub>SB</sub> 2+3=5, A<sub>SA</sub> 1+9=10 |
| 2 | **B** (S→B, f=5) | G(7) | G<sub>SBG</sub> 7+0=7, A<sub>SA</sub> 1+9=10 |
| 3 | **G** (S→B→G, f=7) | 🏁 goal popped: **stop** | A<sub>SA</sub> 1+9=10 |

Path: S → B → G, cost 7. Same answer as the lab version.
</details>
:::end

:::widget astar-graph
4
S 0 2 5
A 2 4 9
B 2 0 3
G 4 2 0
4
S A 1
S B 2
A G 2
B G 5
S
G
:::

:::problem medium | Simulation 5 · Admissible but inconsistent | A* simulation
Admissible everywhere, but not consistent. Compare the two versions of A*.

Directed edges (from → to: cost): S→A: 1, S→B: 2, A→C: 4, B→C: 1, C→G: 4

| node | S | A | B | C | G |
|---|---|---|---|---|---|
| h | 4 | 1 | 5 | 1 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+4=4 (–) | ∅ |
| 1 | **S** (f=4) | A: g = 0+1 = 1, f = 2 (new: add to OPEN); B: g = 0+2 = 2, f = 7 (new: add to OPEN) | A: 1+1=2 (S) · B: 2+5=7 (S) | S |
| 2 | **A** (f=2) | C: g = 1+4 = 5, f = 6 (new: add to OPEN) | C: 5+1=6 (A) · B: 2+5=7 (S) | S, A |
| 3 | **C** (f=6) | G: g = 5+4 = 9, f = 9 (new: add to OPEN) | B: 2+5=7 (S) · G: 9+0=9 (C) | S, A, C |
| 4 | **B** (f=7) | C is CLOSED: skip | G: 9+0=9 (C) | S, A, C, B |
| 5 | **G** (f=9) | 🏁 current = goal: **stop** and rebuild the path | ∅ | S, A, C, B |

**Path (follow the parents back from G): S → A → C → G, cost 9.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | B | C | G |
|---|---|---|---|---|---|
| h | 4 | 1 | 5 | 1 | 0 |
| h\* | 7 | 8 | 5 | 4 | 0 |

- ✅ **Admissible:** h(n) ≤ h\*(n) for every node.
- ❌ **Not consistent:** h(n) > cost + h(m) on S→A, B→C.
- ❌ **Not optimal:** the cheapest path is S → B → C → G with cost 7, but A* returned cost 9, because the heuristic is not consistent, and a node in CLOSED is never re-opened.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+4=4 |
| 1 | **S** (S, f=4) | A(2), B(7) | A<sub>SA</sub> 1+1=2, B<sub>SB</sub> 2+5=7 |
| 2 | **A** (S→A, f=2) | C(6) | C<sub>SAC</sub> 5+1=6, B<sub>SB</sub> 2+5=7 |
| 3 | **C** (S→A→C, f=6) | G(9) | B<sub>SB</sub> 2+5=7, G<sub>SACG</sub> 9+0=9 |
| 4 | **B** (S→B, f=7) | C(4) | C<sub>SBC</sub> 3+1=4, G<sub>SACG</sub> 9+0=9 |
| 5 | **C** (S→B→C, f=4) | G(7) | G<sub>SBCG</sub> 7+0=7, G<sub>SACG</sub> 9+0=9 |
| 6 | **G** (S→B→C→G, f=7) | 🏁 goal popped: **stop** | G<sub>SACG</sub> 9+0=9 |

Path: S → B → C → G, cost 7. ⚠️ **Different** from the lab version: without a CLOSED set, the cheaper path to an already-expanded node is still explored.
</details>
:::end

:::widget astar-graph
5
S 0 2 4
A 2 4 1
B 2 0 5
C 4 2 1
G 6 2 0
5
S A 1
S B 2
A C 4
B C 1
C G 4
S
G
:::

:::problem hard | Simulation 6 · Romania style (bigger) | A* simulation
Eight cities and a typical exam-size graph.

Directed edges (from → to: cost): S→A: 3, S→B: 2, A→C: 4, A→D: 3, B→D: 5, B→E: 6, C→F: 5, D→F: 4, D→E: 2, E→G: 7, F→G: 3

| node | S | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| h | 10 | 8 | 7 | 6 | 4 | 5 | 2 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+10=10 (–) | ∅ |
| 1 | **S** (f=10) | A: g = 0+3 = 3, f = 11 (new: add to OPEN); B: g = 0+2 = 2, f = 9 (new: add to OPEN) | B: 2+7=9 (S) · A: 3+8=11 (S) | S |
| 2 | **B** (f=9) | D: g = 2+5 = 7, f = 11 (new: add to OPEN); E: g = 2+6 = 8, f = 13 (new: add to OPEN) | A: 3+8=11 (S) · D: 7+4=11 (B) · E: 8+5=13 (B) | S, B |
| 3 | **A** (f=11) | C: g = 3+4 = 7, f = 13 (new: add to OPEN); D: g = 3+3 = 6, f = 10 (cheaper than 7 via B: **update**) | D: 6+4=10 (A) · C: 7+6=13 (A) · E: 8+5=13 (B) | S, B, A |
| 4 | **D** (f=10) | F: g = 6+4 = 10, f = 12 (new: add to OPEN); E: 6+2 = 8 ≥ g(E) = 8: no change | F: 10+2=12 (D) · C: 7+6=13 (A) · E: 8+5=13 (B) | S, B, A, D |
| 5 | **F** (f=12) | G: g = 10+3 = 13, f = 13 (new: add to OPEN) | C: 7+6=13 (A) · E: 8+5=13 (B) · G: 13+0=13 (F) | S, B, A, D, F |
| 6 | **C** (f=13) | F is CLOSED: skip | E: 8+5=13 (B) · G: 13+0=13 (F) | S, B, A, D, F, C |
| 7 | **E** (f=13) | G: 8+7 = 15 ≥ g(G) = 13: no change | G: 13+0=13 (F) | S, B, A, D, F, C, E |
| 8 | **G** (f=13) | 🏁 current = goal: **stop** and rebuild the path | ∅ | S, B, A, D, F, C, E |

**Path (follow the parents back from G): S → A → D → F → G, cost 13.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| h | 10 | 8 | 7 | 6 | 4 | 5 | 2 | 0 |
| h\* | 13 | 10 | 12 | 8 | 7 | 7 | 3 | 0 |

- ✅ **Admissible:** h(n) ≤ h\*(n) for every node.
- ❌ **Not consistent:** h(n) > cost + h(m) on S→B, A→D.
- ✅ **Optimal:** the cheapest path costs 13, the same as A*'s answer.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+10=10 |
| 1 | **S** (S, f=10) | A(11), B(9) | B<sub>SB</sub> 2+7=9, A<sub>SA</sub> 3+8=11 |
| 2 | **B** (S→B, f=9) | D(11), E(13) | A<sub>SA</sub> 3+8=11, D<sub>SBD</sub> 7+4=11, E<sub>SBE</sub> 8+5=13 |
| 3 | **A** (S→A, f=11) | C(13), D(10) | D<sub>SAD</sub> 6+4=10, D<sub>SBD</sub> 7+4=11, C<sub>SAC</sub> 7+6=13, E<sub>SBE</sub> 8+5=13 |
| 4 | **D** (S→A→D, f=10) | F(12), E(13) | D<sub>SBD</sub> 7+4=11, F<sub>SADF</sub> 10+2=12, C<sub>SAC</sub> 7+6=13, E<sub>SBE</sub> 8+5=13, E<sub>SADE</sub> 8+5=13 |
| 5 | **D** (S→B→D, f=11) | F(13), E(14) | F<sub>SADF</sub> 10+2=12, C<sub>SAC</sub> 7+6=13, E<sub>SBE</sub> 8+5=13, E<sub>SADE</sub> 8+5=13, F<sub>SBDF</sub> 11+2=13, E<sub>SBDE</sub> 9+5=14 |
| 6 | **F** (S→A→D→F, f=12) | G(13) | C<sub>SAC</sub> 7+6=13, E<sub>SBE</sub> 8+5=13, E<sub>SADE</sub> 8+5=13, F<sub>SBDF</sub> 11+2=13, G<sub>SADFG</sub> 13+0=13, E<sub>SBDE</sub> 9+5=14 |
| 7 | **C** (S→A→C, f=13) | F(14) | E<sub>SBE</sub> 8+5=13, E<sub>SADE</sub> 8+5=13, F<sub>SBDF</sub> 11+2=13, G<sub>SADFG</sub> 13+0=13, E<sub>SBDE</sub> 9+5=14, F<sub>SACF</sub> 12+2=14 |
| 8 | **E** (S→B→E, f=13) | G(15) | E<sub>SADE</sub> 8+5=13, F<sub>SBDF</sub> 11+2=13, G<sub>SADFG</sub> 13+0=13, E<sub>SBDE</sub> 9+5=14, F<sub>SACF</sub> 12+2=14, G<sub>SBEG</sub> 15+0=15 |
| 9 | **E** (S→A→D→E, f=13) | G(15) | F<sub>SBDF</sub> 11+2=13, G<sub>SADFG</sub> 13+0=13, E<sub>SBDE</sub> 9+5=14, F<sub>SACF</sub> 12+2=14, G<sub>SBEG</sub> 15+0=15, G<sub>SADEG</sub> 15+0=15 |
| 10 | **F** (S→B→D→F, f=13) | G(14) | G<sub>SADFG</sub> 13+0=13, E<sub>SBDE</sub> 9+5=14, F<sub>SACF</sub> 12+2=14, G<sub>SBDFG</sub> 14+0=14, G<sub>SBEG</sub> 15+0=15, G<sub>SADEG</sub> 15+0=15 |
| 11 | **G** (S→A→D→F→G, f=13) | 🏁 goal popped: **stop** | E<sub>SBDE</sub> 9+5=14, F<sub>SACF</sub> 12+2=14, G<sub>SBDFG</sub> 14+0=14, G<sub>SBEG</sub> 15+0=15, G<sub>SADEG</sub> 15+0=15 |

Path: S → A → D → F → G, cost 13. Same answer as the lab version.
</details>
:::end

:::widget astar-graph
8
S 0 3 10
A 2 5 8
B 2 1 7
C 4 6 6
D 4 3 4
E 5 0 5
F 7 4 2
G 9 3 0
11
S A 3
S B 2
A C 4
A D 3
B D 5
B E 6
C F 5
D F 4
D E 2
E G 7
F G 3
S
G
:::

:::problem hard | Simulation 7 · A dead end | A* simulation
One branch looks great but never reaches the goal.

Directed edges (from → to: cost): S→A: 1, A→X: 1, S→B: 2, B→C: 2, C→G: 2

| node | S | A | X | B | C | G |
|---|---|---|---|---|---|---|
| h | 5 | 2 | 1 | 4 | 2 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+5=5 (–) | ∅ |
| 1 | **S** (f=5) | A: g = 0+1 = 1, f = 3 (new: add to OPEN); B: g = 0+2 = 2, f = 6 (new: add to OPEN) | A: 1+2=3 (S) · B: 2+4=6 (S) | S |
| 2 | **A** (f=3) | X: g = 1+1 = 2, f = 3 (new: add to OPEN) | X: 2+1=3 (A) · B: 2+4=6 (S) | S, A |
| 3 | **X** (f=3) | no neighbours | B: 2+4=6 (S) | S, A, X |
| 4 | **B** (f=6) | C: g = 2+2 = 4, f = 6 (new: add to OPEN) | C: 4+2=6 (B) | S, A, X, B |
| 5 | **C** (f=6) | G: g = 4+2 = 6, f = 6 (new: add to OPEN) | G: 6+0=6 (C) | S, A, X, B, C |
| 6 | **G** (f=6) | 🏁 current = goal: **stop** and rebuild the path | ∅ | S, A, X, B, C |

**Path (follow the parents back from G): S → B → C → G, cost 6.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | X | B | C | G |
|---|---|---|---|---|---|---|
| h | 5 | 2 | 1 | 4 | 2 | 0 |
| h\* | 6 | ∞ | ∞ | 4 | 2 | 0 |

- ✅ **Admissible:** h(n) ≤ h\*(n) for every node.
- ❌ **Not consistent:** h(n) > cost + h(m) on S→A.
- ✅ **Optimal:** the cheapest path costs 6, the same as A*'s answer.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+5=5 |
| 1 | **S** (S, f=5) | A(3), B(6) | A<sub>SA</sub> 1+2=3, B<sub>SB</sub> 2+4=6 |
| 2 | **A** (S→A, f=3) | X(3) | X<sub>SAX</sub> 2+1=3, B<sub>SB</sub> 2+4=6 |
| 3 | **X** (S→A→X, f=3) | nothing (dead end) | B<sub>SB</sub> 2+4=6 |
| 4 | **B** (S→B, f=6) | C(6) | C<sub>SBC</sub> 4+2=6 |
| 5 | **C** (S→B→C, f=6) | G(6) | G<sub>SBCG</sub> 6+0=6 |
| 6 | **G** (S→B→C→G, f=6) | 🏁 goal popped: **stop** | (empty) |

Path: S → B → C → G, cost 6. Same answer as the lab version.
</details>
:::end

:::widget astar-graph
6
S 0 2 5
A 2 4 2
X 4 5 1
B 2 0 4
C 4 1 2
G 6 2 0
5
S A 1
A X 1
S B 2
B C 2
C G 2
S
G
:::

:::problem hard | Simulation 8 · Ties broken alphabetically | A* simulation
Several states share the same f. Use the stated tie-break rule.

Directed edges (from → to: cost): S→A: 1, S→B: 1, A→C: 2, B→D: 2, C→G: 2, D→G: 2

| node | S | A | B | C | D | G |
|---|---|---|---|---|---|---|
| h | 4 | 3 | 3 | 2 | 2 | 0 |

**Question:** Simulate A* from **S** to **G**. Show OPEN and CLOSED after every step (with g, h, f and the parent of each node), the final path and its cost. Ties: smaller f first, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.

Write your own table (Step · current · OPEN · CLOSED) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to match the CLOSED-set behaviour).
:::sim
**A\* exactly as in the Lab 3 pseudocode** (OPEN / CLOSED sets; a cheaper path to a node in OPEN updates its g, f and parent).

| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |
|---|---|---|---|---|
| 0 | – | – | S: 0+4=4 (–) | ∅ |
| 1 | **S** (f=4) | A: g = 0+1 = 1, f = 4 (new: add to OPEN); B: g = 0+1 = 1, f = 4 (new: add to OPEN) | A: 1+3=4 (S) · B: 1+3=4 (S) | S |
| 2 | **A** (f=4) | C: g = 1+2 = 3, f = 5 (new: add to OPEN) | B: 1+3=4 (S) · C: 3+2=5 (A) | S, A |
| 3 | **B** (f=4) | D: g = 1+2 = 3, f = 5 (new: add to OPEN) | C: 3+2=5 (A) · D: 3+2=5 (B) | S, A, B |
| 4 | **C** (f=5) | G: g = 3+2 = 5, f = 5 (new: add to OPEN) | D: 3+2=5 (B) · G: 5+0=5 (C) | S, A, B, C |
| 5 | **D** (f=5) | G: 3+2 = 5 ≥ g(G) = 5: no change | G: 5+0=5 (C) | S, A, B, C, D |
| 6 | **G** (f=5) | 🏁 current = goal: **stop** and rebuild the path | ∅ | S, A, B, C, D |

**Path (follow the parents back from G): S → A → C → G, cost 5.**

**Check the heuristic** (h\* = the true cheapest cost to the goal):

| node | S | A | B | C | D | G |
|---|---|---|---|---|---|---|
| h | 4 | 3 | 3 | 2 | 2 | 0 |
| h\* | 5 | 4 | 4 | 2 | 2 | 0 |

- ✅ **Admissible:** h(n) ≤ h\*(n) for every node.
- ✅ **Consistent:** h(n) ≤ c(n, m) + h(m) on every edge.
- ✅ **Optimal:** the cheapest path costs 5, the same as A*'s answer.

<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>

| Step | Pop (expand) | Pushed | Fringe after the step (sorted, g + h = f) |
|---|---|---|---|
| 0 | – | S | S<sub>S</sub> 0+4=4 |
| 1 | **S** (S, f=4) | A(4), B(4) | A<sub>SA</sub> 1+3=4, B<sub>SB</sub> 1+3=4 |
| 2 | **A** (S→A, f=4) | C(5) | B<sub>SB</sub> 1+3=4, C<sub>SAC</sub> 3+2=5 |
| 3 | **B** (S→B, f=4) | D(5) | C<sub>SAC</sub> 3+2=5, D<sub>SBD</sub> 3+2=5 |
| 4 | **C** (S→A→C, f=5) | G(5) | D<sub>SBD</sub> 3+2=5, G<sub>SACG</sub> 5+0=5 |
| 5 | **D** (S→B→D, f=5) | G(5) | G<sub>SACG</sub> 5+0=5, G<sub>SBDG</sub> 5+0=5 |
| 6 | **G** (S→A→C→G, f=5) | 🏁 goal popped: **stop** | G<sub>SBDG</sub> 5+0=5 |

Path: S → A → C → G, cost 5. Same answer as the lab version.
</details>
:::end

:::widget astar-graph
6
S 0 2 4
A 2 4 3
B 2 0 3
C 4 3 2
D 4 1 2
G 6 2 0
6
S A 1
S B 1
A C 2
B D 2
C G 2
D G 2
S
G
:::

### A*, UCS and Greedy on the same graph

Simulation 6's graph, run three ways:

**Uniform cost (f = g):** expanded S, B, A, D, C, D, E, E, E, F, F, F, G → path S → A → D → F → G, cost 13.

**Greedy best-first (f = h):** expanded S, B, D, F, G → path S → B → D → F → G, cost 14.

**A* (f = g + h):** expanded S, B, A, D, D, F, C, E, E, F, G → path S → A → D → F → G, cost 13.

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
