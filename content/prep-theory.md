# 📝 Theory: short answers

Short theory questions on **A\*** and **CSP**, each with an answer of about three lines, the length that fits a 2–5 mark answer. Most come straight from your **Lab 3 A\* slides** and the **CSP lecture (Russell & Norvig ch. 6)**. The rest are the standard **"how do you make it better?"** questions.

:::tip How to use this page
Read the question, say or write your answer, **then** open ✅ Answer. Tick **Solved** when you can answer it without looking. For a 5-mark question, give the definition, one example and one consequence: that's usually the full answer.
:::

## A* basics (Lab 3 slides)

:::problem basic | What is the goal of a search algorithm? Give two real examples. | slides 3
:::answer
A search algorithm explores possible states to find a path from a **start state** to a **goal state**, usually the **least-cost** path. Examples from the slides: robot navigation, Google Maps routing, game AI movement and maze solving.
:::end

:::problem basic | Uninformed vs informed search | slides 4
:::answer
**Uninformed** search has no extra knowledge about the goal and explores blindly (BFS, DFS, Uniform Cost Search). **Informed** search uses a **heuristic**, an estimate of the distance to the goal, to explore the most promising states first (Greedy best-first, A\*). A\* is one of the most efficient informed path-finding algorithms.
:::end

:::problem basic | What is the relationship between A* and Dijkstra's algorithm? | slides 5–7
:::answer
Dijkstra expands the node with the smallest cost **from the start**, f(n) = g(n), so it only uses the past cost. A\* adds a heuristic, f(n) = g(n) + h(n), which guides the search toward the goal. If **h(n) = 0 everywhere**, A\* becomes exactly Dijkstra's algorithm.
:::end

:::problem basic | Explain f(n) = g(n) + h(n). | slides 6
:::answer
**g(n)** is the actual cost from the start to n (the past cost), **h(n)** is the estimated cost from n to the goal (the heuristic), and **f(n)** is the estimated total cost of the cheapest path through n. A\* always expands the node with the **minimum f(n)**.
:::end

:::problem basic | What is a heuristic? Give two examples. | slides 8–9
:::answer
A heuristic is an **estimate of the remaining distance** to the goal. It doesn't have to be exact, only good enough to guide the search: the slide's example estimates 5 steps when the real cost is 7. Examples: straight-line (Euclidean) distance for navigation, and **Manhattan distance** |x₁ − x₂| + |y₁ − y₂| on a grid.
:::end

:::problem basic | Compute the Manhattan heuristic from (1, 2) to (4, 5). | slides 9
:::answer
h = |4 − 1| + |5 − 2| = 3 + 3 = **6**. That's the number of up/down/left/right steps needed on an empty grid, which makes it **admissible** for 4-way movement: walls can only make the real path longer.
:::end

:::problem basic | What are the OPEN and CLOSED sets? | slides 11
:::answer
**OPEN** holds the nodes discovered but **not yet expanded** (the frontier), and A\* always picks the lowest-f node from it. **CLOSED** holds the nodes **already expanded**, which aren't expanded again. The search starts with OPEN = {start} and CLOSED = ∅.
:::end

:::problem medium | What is tentative_g, and why the condition tentative_g < g(neighbour)? | slides 10 & 15
:::answer
tentative_g = g(current) + distance(current, neighbour) is the cost of reaching the neighbour **through the current node**. If it's **smaller** than the neighbour's known g, a **better path** has been found, so its g, f and parent are updated. Example from the slide: g(A) = 2 and distance(A, B) = 1, so g(B) = 3.
:::end

:::problem medium | What is the parent array for? | slides 10 & 14
:::answer
parent[n] stores the node we came from when n got its best g. When the goal is reached, following the parents **backwards** (goal → parent → … → start) and reversing gives the path. That's what ReconstructPath does.
:::end

:::problem medium | What are the two most important steps in the A* pseudocode? | slides 15
:::answer
1) **Choose the node in OPEN with the lowest f(n)**, so the most promising node is always explored first. 2) **If tentative_g < g(neighbour), update it**, so a better path found later replaces a worse one. Together they make A\* find the least-cost path.
:::end

:::problem medium | When is A* complete and optimal? | slides 16
:::answer
With an **admissible** heuristic, A\* is **complete** (it finds a solution if one exists) and **optimal** (it finds the least-cost path). Admissible means the heuristic **never overestimates**: h(n) ≤ the true cost to the goal. For example, if the real distance is 10, h must be ≤ 10.
:::end

:::problem basic | Give applications, advantages and limitations of A*. | slides 17
:::answer
**Applications:** GPS navigation, robot motion planning, video game AI, network routing, autonomous vehicles. **Advantages:** very efficient, and it finds the optimal path. **Limitations:** it uses a lot of **memory** (every frontier node is stored), and its performance depends on the **quality of the heuristic**.
:::end

## A* optimisation

:::problem medium | How can you make A* expand fewer nodes? | optimisation
:::answer
Use a **better heuristic**: one that is larger (closer to the true cost) but still admissible. If h₂(n) ≥ h₁(n) for every n, h₂ **dominates** h₁ and never expands more nodes. The perfect heuristic h = h\* expands only the nodes on the optimal path.
:::end

:::problem medium | How do you stop A* from re-expanding the same node? | optimisation
:::answer
Keep a **CLOSED set** (or a `best_g` table), and only re-add a node when a **strictly cheaper** g is found. Also skip **stale** queue entries: if a popped entry's g is larger than the best known g for that node, ignore it. This avoids repeated work and infinite loops on cycles.
:::end

:::problem medium | What is weighted A*? | optimisation
:::answer
Weighted A\* uses **f = g + w·h with w > 1**. It trusts the heuristic more, so it heads for the goal faster and expands fewer nodes. The price is **optimality**: the path found costs at most w × the optimal cost.
:::end

:::problem medium | A* runs out of memory. What can you do? | optimisation
:::answer
Memory is A\*'s main weakness, because every generated node is kept in OPEN. **IDA\*** (iterative-deepening A\*) runs depth-first searches with an increasing f-limit, using memory only linear in the depth. **SMA\*** keeps as many nodes as fit in memory and drops the worst ones when it's full.
:::end

:::problem hard | Admissible vs consistent heuristic | optimisation
:::answer
**Admissible:** h(n) ≤ true cost to the goal (never overestimates). **Consistent:** h(n) ≤ cost(n, m) + h(m) for every edge (the triangle inequality). Consistent implies admissible. A\* with a CLOSED set that never re-opens nodes needs **consistency** to stay optimal, while admissibility is enough if better paths can re-open nodes.
:::end

:::problem medium | How do you invent an admissible heuristic? | optimisation
:::answer
**Relax the problem**: remove a rule and use the exact cost of the easier problem. "The robot may walk through walls" gives Manhattan or straight-line distance, and "tiles can jump anywhere" gives the misplaced-tiles count for the 8-puzzle. A relaxed problem's cost can never exceed the real one, so the heuristic is admissible.
:::end

:::problem medium | Compare UCS, Greedy best-first and A*. | optimisation
:::answer
**UCS** (f = g) is optimal but expands in every direction. **Greedy** (f = h) heads straight for the goal and is fast, but **not optimal**. **A\*** (f = g + h) is optimal with an admissible h and expands fewer nodes than UCS. Only the priority changes between the three.
:::end

## CSP basics (lecture slides)

:::problem basic | Define a CSP and its solution. | slides 2 & 5
:::answer
A CSP has a finite set of **variables**, a **domain** of possible values for each, and a set of **constraints** that limit the values the variables can take. A **solution** assigns a value to every variable so that **all constraints are satisfied**: a complete and consistent assignment.
:::end

:::problem basic | Formulate map colouring (A–E, three colours) as a CSP. | slides 4–5
:::answer
**Variables:** A, B, C, D, E. **Domains:** {red, green, blue} for each. **Constraints:** A≠B, A≠C, A≠E, A≠D, B≠C, C≠D, D≠E (adjacent regions differ). One solution: A = red, B = green, C = blue, D = green, E = blue.
:::end

:::problem basic | What tasks can be solved on a CSP? | slides 2 & 8
:::answer
Decide **whether a solution exists**, **find one** solution, **find all** solutions, or find the **best** solution under an objective function. Any of these can also start from a partial assignment. Another task is transforming the network into an equivalent one that's **easier to solve**.
:::end

:::problem medium | Give the formal definition of a constraint network. | slides 6
:::answer
A set of variables X = {x₁, …, xₙ}, each with a (usually finite) domain {d₁, …, dₙ}, and a set of constraints {c₁, …, cₘ}. Each constraint is a **relation** over a subset of the variables: Rᵢ ⊆ Dᵢ₁ × … × Dᵢₖ, the allowed combinations of values.
:::end

:::problem basic | Unary, binary and higher-order constraints | slides 6 & 16
:::answer
**Unary:** one variable (SA ≠ green). **Binary:** two variables (SA ≠ WA). **Higher-order:** three or more variables (the column constraints in cryptarithmetic, like O + O = R + 10·C₁).
:::end

:::problem basic | What is a constraint graph? | slides 15
:::answer
In a **binary CSP** every constraint relates two variables. The constraint graph has one **node per variable** and an **edge (arc) per constraint**. For Australia, WA–NT, WA–SA, NT–SA, … are edges, and Tasmania (T) has no edges because it borders no other region.
:::end

:::problem medium | Formulate class scheduling as a CSP. | slides 7
:::answer
**Variables:** courses C₁…Cᵢ, rooms R₁…Rⱼ, time slots T₁…Tₖ. **Domains:** the professors who can teach each course, room numbers, time slots. **Constraints:** at most one class per room per time slot; a professor can't teach two classes in the same slot or more than two classes in total.
:::end

## Solving CSPs (lecture slides)

:::problem basic | Name the methods for solving CSPs. | slides 9
:::answer
**Systematic search** (generate-and-test, backtracking), **constraint propagation** (node and arc consistency), **variable-ordering** and **value-ordering** heuristics, and intelligent backtracking (backjumping, dependency-directed backtracking).
:::end

:::problem basic | What is backtracking search? | slides 10 & 17
:::answer
It's **depth-first search** that assigns **one variable per level** and checks the constraints right away. If no value is consistent for a variable, it's a **dead end**, so go back and change the previous variable. It stops when a solution is found or every value of the first variable has been tried. It can solve n-queens for n ≈ 25.
:::end

:::problem medium | Why does backtracking only consider one variable per node? | slides 17
:::answer
Variable assignments are **commutative**: [WA = red then NT = green] is the same as [NT = green then WA = red]. So fixing one variable per level of the tree loses nothing, and it avoids exploring the same assignment in many different orders.
:::end

:::problem medium | What are the problems with plain backtracking, and their fixes? | slides 11
:::answer
**Thrashing:** it keeps repeating the same failed assignments, which consistency checking and intelligent backtracking help with. **Inefficiency:** it explores parts of the search space that are unlikely to succeed, which variable ordering helps with.
:::end

:::problem basic | Node consistency vs arc consistency | slides 12
:::answer
A node X is **node-consistent** if every value in its domain satisfies X's **unary** constraints. An arc (X, Y) is **arc-consistent** if for **every** value x of X there is **some** value y of Y that satisfies the constraint. A graph is node- or arc-consistent when all its nodes or arcs are.
:::end

:::problem basic | What is constraint propagation? | slides 12 & 29
:::answer
Repeatedly **reducing each variable's domain** to be consistent with its constraints, so the effect of one restriction spreads to other variables. Arc consistency is the simplest form. It's used to detect failures early and shrink the search space.
:::end

## CSP optimisation

:::problem medium | Which three questions make backtracking faster? | slides 22
:::answer
1) **Which variable** should be assigned next? (MRV, degree.) 2) In **what order** should its values be tried? (LCV.) 3) Can we **detect inevitable failure early**? (Forward checking, arc consistency.) These general-purpose methods give huge speed-ups.
:::end

:::problem basic | MRV (most constrained variable) | slides 23–24
:::answer
Choose the variable with the **fewest legal values** left (minimum remaining values). It's the variable most likely to fail, so failure is found early ("fail-first"). Slide example: after WA = red, NT and SA have only 2 values, so one of them is chosen next.
:::end

:::problem basic | Degree heuristic | slides 23 & 25
:::answer
Choose the variable involved in the **most constraints with unassigned variables** (the most constraining variable). It's used as a **tie-breaker** for MRV, and to pick the **first** variable. In Australia it picks **SA** first, because SA borders 5 regions.
:::end

:::problem basic | LCV (least constraining value) | slides 23 & 26
:::answer
Once the variable is chosen, try first the value that **rules out the fewest values** in the remaining variables' domains, which keeps maximum flexibility for later. Slide example: with WA = red and NT = green, Q = red leaves SA 1 value, while Q = blue leaves SA 0, so try red first.
:::end

:::problem medium | Why is MRV fail-first but LCV fail-last? | optimisation
:::answer
Every variable must get a value eventually, so it's best to discover early that a partial assignment is doomed: pick the most constrained variable. But only **one** value per variable needs to work, so try the value most likely to succeed first.
:::end

:::problem basic | What is forward checking? | slides 27–28
:::answer
Keep track of the **remaining legal values** of the unassigned variables. After each assignment, remove the conflicting values from the **neighbours'** domains, and **stop (backtrack) as soon as any variable has no legal values**. Slide example: after WA = R, Q = G, V = B, SA's domain becomes empty.
:::end

:::problem medium | What failure does forward checking miss? | slides 29
:::answer
FC only propagates from **assigned** to **unassigned** variables. After WA = red and Q = green, NT = {blue} and SA = {blue}: neither is empty, so FC continues, but NT and SA are neighbours and **can't both be blue**. Constraint propagation (arc consistency) detects this immediately.
:::end

:::problem medium | Forward checking vs AC-3 | slides 27–36
:::answer
**FC** checks only the arcs from the variable just assigned to its unassigned neighbours. **AC-3** checks **every** arc and keeps propagating: if X loses a value, its neighbours are rechecked. So AC-3 detects failure **earlier**, but costs more per step. It can run as a preprocessor or after every assignment (MAC).
:::end

:::problem medium | In AC-3, why are neighbours re-checked when X loses a value? | slides 35–37
:::answer
An arc (Z, X) was consistent because each value of Z had a supporting value in X. If the value just deleted from X was that support, some value of Z may now have **no support**, so every arc (Z, X) pointing into X must be added back to the queue.
:::end

:::problem hard | What is the time complexity of AC-3? | slides 37
:::answer
**O(c · d³)**, for c constraints (arcs) and domain size d. Checking one arc (RM-INCONSISTENT-VALUES) is **O(d²)**: each x is compared with each y. Each arc can be re-added to the queue at most d times, once per deleted value.
:::end

:::problem hard | Does arc consistency always solve a CSP? | theory
:::answer
**No.** It only guarantees each value has *some* support on each single constraint. Example: three mutually adjacent regions with two colours: every arc is consistent, but there is no solution. So arc consistency shrinks the domains, and backtracking is still needed to finish.
:::end

:::problem medium | Generate-and-test vs backtracking | slides 9–10
:::answer
**Generate-and-test** builds complete assignments (dⁿ of them) and checks each one only at the end. **Backtracking** checks constraints after **every** assignment and abandons a partial assignment as soon as it breaks a constraint, cutting off whole subtrees, so it's far faster.
:::end
