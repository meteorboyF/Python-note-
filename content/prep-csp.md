# 🧩 CSP simulation & pseudocode

A **Constraint Satisfaction Problem** asks you to give every variable a value so that **all constraints hold**. The exam can ask you to **formulate** a CSP, **write the backtracking pseudocode**, and **simulate** backtracking (with forward checking, MRV, degree, LCV) or AC-3. This page covers all of it, and every simulation answer was produced by a solver.

:::analogy Seating guests at a wedding
Each guest (variable) needs a table (value). Some pairs of guests must not sit together (constraints). You seat guests one by one. When someone has no allowed table left, you go back and re-seat the previous guest: that's **backtracking**. Crossing tables off other guests' lists as you go is **forward checking**. Seating the guest with the fewest options first is **MRV**.
:::

## 1. What a CSP is (formulation)

A CSP has three parts:

| Part | Meaning | Map colouring (Australia) |
|---|---|---|
| **Variables** X | the things to decide | WA, NT, Q, NSW, V, SA, T |
| **Domains** D | the allowed values for each variable | {R, G, B} for every region |
| **Constraints** C | rules on combinations of values | neighbours differ: WA ≠ NT, WA ≠ SA, NT ≠ SA, … |

- An **assignment** gives values to some variables. It's **consistent** if no constraint is broken, and **complete** if every variable has a value. A **solution** is a complete, consistent assignment.
- **Constraint graph:** one node per variable, and an edge between two variables that share a constraint.
- Constraint types: **unary** (one variable: SA ≠ G), **binary** (two variables: SA ≠ WA), **global / higher-order** (many variables: Alldiff).

### Common formulations

| Problem | Variables | Domain | Constraints |
|---|---|---|---|
| N-Queens | Q₁ … Qₙ (one per column) | row 1 … n | Qᵢ ≠ Qⱼ, \|Qᵢ − Qⱼ\| ≠ \|i − j\| (no shared row or diagonal) |
| Sudoku | the 81 cells | 1 … 9 | Alldiff in every row, column and 3 × 3 box; given cells fixed |
| Cryptarithmetic (TWO + TWO = FOUR) | T, W, O, F, U, R and carries C₁, C₂, C₃ | digits 0 … 9 (carries 0/1) | Alldiff(T, W, O, F, U, R); O + O = R + 10·C₁; C₁ + W + W = U + 10·C₂; C₂ + T + T = O + 10·C₃; C₃ = F; T, F ≠ 0 |
| Exam timetable | each exam | time slots | exams sharing a student get different slots |

## 2. The two algorithms on your slides (and which to study)

Your lecture has exactly two pseudocodes: **Recursive Backtracking** (slide 18) and **AC-3** (slide 37). They do different jobs, so **study both**. Backtracking is the one to know best.

| | **Backtracking search** | **AC-3 (arc consistency)** |
|---|---|---|
| What it is | The **search** algorithm that actually finds a solution | A **constraint propagation** (pre-processing / pruning) algorithm |
| What it returns | A complete, consistent assignment, or failure | Smaller domains (or an empty domain, meaning no solution) |
| Can it solve the CSP alone? | **Yes** | Usually **no**: it only shrinks domains (simulation 7 is a lucky exception) |
| How the two fit together | MRV / degree / LCV decide its order; forward checking or AC-3 run inside it | Run before the search, or after every assignment (MAC) |
| Likely exam questions | write the pseudocode; simulate on a map (with MRV, degree, LCV, forward checking tables like slide 28) | write the pseudocode; run it on a small CSP; "why is it better than forward checking?" |
| Priority | ⭐⭐⭐ learn it by heart | ⭐⭐ learn it, and be able to trace a few arcs |

:::boss How to split your time
1. **Backtracking pseudocode:** memorise the short version below (10 lines).
2. **Simulation with forward checking:** practise the domain table exactly like slide 28 (rows "After WA", "After Q", …). That's the most likely simulation question.
3. **MRV, degree, LCV:** one-line definitions plus the slide examples (MRV picks NT after WA; degree picks SA first; LCV prefers Q = red because it leaves SA one value).
4. **AC-3:** memorise the pseudocode, and understand "for every x of X there's some allowed y". Practise simulations 7 and 8.
:::

### Backtracking search: the version to write

```pseudo
SOLVE(csp, assignment = {}):
    if assignment is complete:
        return assignment
    var ← pick an unassigned variable from csp
    for each val in domain of var:
        if val satisfies all constraints in csp given assignment:
            result ← SOLVE(csp, assignment ∪ {var: val})
            if result ≠ failure:
                return result
    return failure
```

With a comment on every line:

```pseudo
# assignment starts empty: no variable has a value yet
SOLVE(csp, assignment = {}):
    # base case: every variable has a value, and each one passed the check
    if assignment is complete:
        # → this is a solution
        return assignment
    # choose the next variable (in the given order, or by MRV / degree)
    var ← pick an unassigned variable from csp
    # try its values one at a time (in the given order, or by LCV)
    for each val in domain of var:
        # consistency check: no constraint with an already-assigned variable breaks
        if val satisfies all constraints in csp given assignment:
            # go one level deeper with a NEW assignment that also contains var = val
            result ← SOLVE(csp, assignment ∪ {var: val})
            # the deeper call found a complete solution
            if result ≠ failure:
                # → pass it all the way up
                return result
            # (no undo needed: the old assignment was never changed, so the
            #  next val is tried against it. That IS the backtrack.)
    # no value works for var → return to the caller, which tries its next value
    return failure
```

The 6 things you must not miss: the **base case**, **pick a variable**, **loop over its values**, the **consistency check**, **recurse with var = val added and return on success**, and **return failure** after the loop.

- "pick an unassigned variable" is where **MRV / degree** plug in.
- "for each val in domain of var" is where **LCV** plugs in (it decides the order of the values).
- With **forward checking**, after choosing val you cross it off the neighbours' domains. If one becomes empty, skip this val straight away instead of recursing.

:::note The slide's version (slide 18), and the one difference
```pseudo
function RECURSIVE-BACKTRACKING(assignment, csp) returns a solution, or failure
    if assignment is complete then return assignment
    var ← SELECT-UNASSIGNED-VARIABLE(Variables[csp], assignment, csp)
    for each value in ORDER-DOMAIN-VALUES(var, assignment, csp) do
        if value is consistent with assignment according to Constraints[csp] then
            add {var = value} to assignment
            result ← RECURSIVE-BACKTRACKING(assignment, csp)
            if result ≠ failure then return result
            remove {var = value} from assignment
    return failure
```
It's the same algorithm. The slide **changes one shared assignment** (`add`), so it must **undo** it (`remove`) before trying the next value. Your version passes a **new** assignment (`assignment ∪ {var: val}`), so nothing needs undoing. If a question asks "where does the backtracking happen?", say: in the slide version, at `remove`; in this version, when the loop moves on to the next value, because the recursive call returned failure.
:::

### AC-3 (slide 37, word for word)

```pseudo
function AC-3(csp) returns the CSP, possibly with reduced domains
    queue ← all the arcs in csp
    while queue is not empty do
        (Xi, Xj) ← REMOVE-FIRST(queue)
        if RM-INCONSISTENT-VALUES(Xi, Xj) then
            for each Xk in NEIGHBORS[Xi] do
                add (Xk, Xi) to queue

function RM-INCONSISTENT-VALUES(Xi, Xj) returns true iff a value was removed
    removed ← false
    for each x in DOMAIN[Xi] do
        if no value y in DOMAIN[Xj] allows (x, y) to satisfy constraint(Xi, Xj)
            then delete x from DOMAIN[Xi];  removed ← true
    return removed
```

With a comment on every line:

```pseudo
# make every arc consistent (shrinks domains)
function AC-3(csp)
    # each constraint X–Y gives two arcs: (X, Y) and (Y, X)
    queue ← all the arcs in csp
    while queue is not empty do
        # check one arc: does every value of Xi have a partner in Xj?
        (Xi, Xj) ← REMOVE-FIRST(queue)
        # true if some values of Xi were deleted
        if RM-INCONSISTENT-VALUES(Xi, Xj) then
            # Xi shrank, so arcs pointing INTO Xi may break now
            for each Xk in NEIGHBORS[Xi] do
                # → re-check them
                add (Xk, Xi) to queue

# the "revise" step for one arc
function RM-INCONSISTENT-VALUES(Xi, Xj)
    # nothing deleted yet
    removed ← false
    # test every value of Xi
    for each x in DOMAIN[Xi] do
        # x has no supporting value in Xj
        if no y in DOMAIN[Xj] satisfies (x, y)
            # → x can never be part of a solution: remove it
            then delete x from DOMAIN[Xi]
                 removed ← true
    # tells AC-3 whether to re-queue neighbours
    return removed
```

- **Arc (Xi, Xj) is consistent** if for **every** x in Xi there is **some** allowed y in Xj. RM-INCONSISTENT-VALUES deletes the x's with no partner.
- If **Xi lost a value**, every arc **pointing into Xi**, (Xk, Xi), must be re-checked, because Xk's values might have relied on the deleted x.
- If any domain becomes **empty**, the CSP has **no solution** (with the current assignments).
- Complexity: **O(c · d³)**: checking one arc is O(d²), and each arc can be re-added at most d times.

:::note Other versions you may see
The newer textbook edition calls RM-INCONSISTENT-VALUES **REVISE**, returns **false as soon as a domain is empty**, skips re-adding (Xj, Xi), and adds an **INFERENCE** step to backtracking. They're the same ideas. In the exam, write the **slide versions above**.
:::

## 3. The heuristics

| Heuristic | Chooses | Rule | Why |
|---|---|---|---|
| **MRV** (minimum remaining values, "most constrained variable", "fail-first") | the variable | the one with the **fewest legal values left** | it's the most likely to fail, so find out early |
| **Degree** | the variable (tie-break for MRV) | the one involved in the **most constraints with unassigned variables** | reduces future branching; it picks SA first in Australia (degree 5) |
| **LCV** (least constraining value) | the value | the value that **rules out the fewest values** in neighbours' domains | leaves the most room for a solution ("fail-last" for values) |

:::boss Remember the asymmetry
**Variables: fail first** (MRV, so dead ends show up early). **Values: fail last** (LCV, so we're most likely to succeed). We have to assign every variable anyway, but we only need *one* value that works.
:::

## 4. Forward checking vs arc consistency

**Forward checking** (slides 25–28): after assigning X = v, remove v (and any other conflicting value) from the domains of X's **unassigned neighbours**. If a domain becomes **empty**, stop and backtrack immediately.

**Arc consistency** (slides 30–36): check **every** arc, including arcs between two unassigned variables, and keep propagating until nothing changes.

The slides' example: after **WA = R** and **Q = G**, forward checking leaves NT = {B} and SA = {B}. Neither is empty, so FC carries on, but NT and SA are neighbours and **can't both be blue**. AC-3 checks the arc (SA, NT), deletes B, and SA becomes empty: failure is detected **earlier** (simulation 8).

## 5. Try it: the CSP simulator

Pick the variable order, the value order and the inference, then step through the search. The narration says why each variable and value was chosen, the domain table shows what forward checking or AC-3 removed, and each backtrack is shown.

:::widget csp-map
vars: WA NT Q NSW V SA T
domain: R G B
edges: WA-NT WA-SA NT-SA NT-Q SA-Q SA-NSW SA-V Q-NSW NSW-V
pos: WA 0 3  NT 2 5  SA 3 2.6  Q 4.4 5  NSW 5 2.6  V 3.8 0.4  T 4.8 -1
:::

## Simulation practice (answers computed by a solver)

For the map problems, the simulator under the problem is preloaded with the same map. Set the same options and step through it.

:::problem basic | Slide 28 · Forward checking table (WA = R, then Q = G, then V = B) | forward checking
This is the exact example from your slides. Fill in the table of remaining domains after each assignment, then say what forward checking does next.
:::sim
After each assignment, cross the assigned colour off every **unassigned neighbour**:

| | WA | NT | Q | NSW | V | SA | T |
|---|---|---|---|---|---|---|---|
| Domains | RGB | RGB | RGB | RGB | RGB | RGB | RGB |
| After WA = R | **(R)** | GB | RGB | RGB | RGB | GB | RGB |
| After Q = G | **(R)** | B | **(G)** | RB | RGB | B | RGB |
| After V = B | **(R)** | B | **(G)** | R | **(B)** | ∅ 💥 | RGB |

- After WA = R: NT and SA lose R.
- After Q = G: NT, SA and NSW lose G, so NT = {B} and SA = {B}. (They're neighbours and can't both be blue, but FC doesn't notice. AC-3 would, see simulation 8.)
- After V = B: SA and NSW lose B, so **SA's domain is empty**. Forward checking stops here and **backtracks** (undo V = B and try V's next value), without assigning anything else.
:::end

:::problem basic | Simulation 1 · Plain backtracking (Australia) | CSP simulation
Colour the map of Australia with R, G, B so that neighbours differ.

**Question:** Use plain backtracking with variable order **WA, NT, SA, NSW, Q, V, T** and value order R, G, B. Show every assignment, conflict and backtrack.

Write each step on paper: which variable is chosen (and why), which value is tried, what is pruned, and every backtrack. Then compare with the answer.
:::sim
| Step | Action | Assignment after the step |
|---|---|---|
| 1 | Choose **WA** (next in the given order) | – |
| 2 | ✅ WA=R | WA=R |
| 3 | Choose **NT** (next in the given order) | WA=R |
| 4 | Try NT=R: ❌ conflicts with WA=R | WA=R |
| 5 | ✅ NT=G | WA=R, NT=G |
| 6 | Choose **SA** (next in the given order) | WA=R, NT=G |
| 7 | Try SA=R: ❌ conflicts with WA=R | WA=R, NT=G |
| 8 | Try SA=G: ❌ conflicts with NT=G | WA=R, NT=G |
| 9 | ✅ SA=B | WA=R, NT=G, SA=B |
| 10 | Choose **NSW** (next in the given order) | WA=R, NT=G, SA=B |
| 11 | ✅ NSW=R | WA=R, NT=G, SA=B, NSW=R |
| 12 | Choose **Q** (next in the given order) | WA=R, NT=G, SA=B, NSW=R |
| 13 | Try Q=R: ❌ conflicts with NSW=R | WA=R, NT=G, SA=B, NSW=R |
| 14 | Try Q=G: ❌ conflicts with NT=G | WA=R, NT=G, SA=B, NSW=R |
| 15 | Try Q=B: ❌ conflicts with SA=B | WA=R, NT=G, SA=B, NSW=R |
| 16 | ⏪ **Q has no values left: backtrack** | WA=R, NT=G, SA=B, NSW=R |
| 17 | ↩️ undo NSW=R, try the next value | WA=R, NT=G, SA=B |
| 18 | ✅ NSW=G | WA=R, NT=G, SA=B, NSW=G |
| 19 | Choose **Q** (next in the given order) | WA=R, NT=G, SA=B, NSW=G |
| 20 | ✅ Q=R | WA=R, NT=G, SA=B, NSW=G, Q=R |
| 21 | Choose **V** (next in the given order) | WA=R, NT=G, SA=B, NSW=G, Q=R |
| 22 | ✅ V=R | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R |
| 23 | Choose **T** (next in the given order) | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R |
| 24 | ✅ T=R | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R, T=R |
| 25 | 🏁 **Solution found** | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R, T=R |

**Solution:** WA = R, NT = G, SA = B, NSW = G, Q = R, V = R, T = R. Backtracks: 1.
:::end

:::widget csp-map
vars: WA NT SA NSW Q V T
domain: R G B
edges: WA-NT WA-SA NT-SA NT-Q SA-Q SA-NSW SA-V Q-NSW NSW-V
pos: WA 0 3  NT 2 5  SA 3 2.6  Q 4.4 5  NSW 5 2.6  V 3.8 0.4  T 4.8 -1
:::

:::problem basic | Simulation 2 · Plain backtracking on a 6-region map | CSP simulation
A map where the fixed order walks into dead ends twice.

**Question:** Colour regions A–F (edges A–B, A–C, B–C, B–D, B–E, B–F, C–E, C–F, D–F) with R, G, B using plain backtracking, order A, B, C, D, E, F and values R, G, B.

Write each step on paper: which variable is chosen (and why), which value is tried, what is pruned, and every backtrack. Then compare with the answer.
:::sim
| Step | Action | Assignment after the step |
|---|---|---|
| 1 | Choose **A** (next in the given order) | – |
| 2 | ✅ A=R | A=R |
| 3 | Choose **B** (next in the given order) | A=R |
| 4 | Try B=R: ❌ conflicts with A=R | A=R |
| 5 | ✅ B=G | A=R, B=G |
| 6 | Choose **C** (next in the given order) | A=R, B=G |
| 7 | Try C=R: ❌ conflicts with A=R | A=R, B=G |
| 8 | Try C=G: ❌ conflicts with B=G | A=R, B=G |
| 9 | ✅ C=B | A=R, B=G, C=B |
| 10 | Choose **D** (next in the given order) | A=R, B=G, C=B |
| 11 | ✅ D=R | A=R, B=G, C=B, D=R |
| 12 | Choose **E** (next in the given order) | A=R, B=G, C=B, D=R |
| 13 | ✅ E=R | A=R, B=G, C=B, D=R, E=R |
| 14 | Choose **F** (next in the given order) | A=R, B=G, C=B, D=R, E=R |
| 15 | Try F=R: ❌ conflicts with D=R | A=R, B=G, C=B, D=R, E=R |
| 16 | Try F=G: ❌ conflicts with B=G | A=R, B=G, C=B, D=R, E=R |
| 17 | Try F=B: ❌ conflicts with C=B | A=R, B=G, C=B, D=R, E=R |
| 18 | ⏪ **F has no values left: backtrack** | A=R, B=G, C=B, D=R, E=R |
| 19 | ↩️ undo E=R, try the next value | A=R, B=G, C=B, D=R |
| 20 | Try E=G: ❌ conflicts with B=G | A=R, B=G, C=B, D=R |
| 21 | Try E=B: ❌ conflicts with C=B | A=R, B=G, C=B, D=R |
| 22 | ⏪ **E has no values left: backtrack** | A=R, B=G, C=B, D=R |
| 23 | ↩️ undo D=R, try the next value | A=R, B=G, C=B |
| 24 | Try D=G: ❌ conflicts with B=G | A=R, B=G, C=B |
| 25 | ✅ D=B | A=R, B=G, C=B, D=B |
| 26 | Choose **E** (next in the given order) | A=R, B=G, C=B, D=B |
| 27 | ✅ E=R | A=R, B=G, C=B, D=B, E=R |
| 28 | Choose **F** (next in the given order) | A=R, B=G, C=B, D=B, E=R |
| 29 | ✅ F=R | A=R, B=G, C=B, D=B, E=R, F=R |
| 30 | 🏁 **Solution found** | A=R, B=G, C=B, D=B, E=R, F=R |

**Solution:** A = R, B = G, C = B, D = B, E = R, F = R. Backtracks: 2.
:::end

:::widget csp-map
vars: A B C D E F
domain: R G B
edges: A-B A-C B-C B-D B-E B-F C-E C-F D-F
pos: A 0 2  B 2 4  C 2 0  D 4.5 5  E 4 0.6  F 5 2.6
:::

:::problem medium | Simulation 3 · Forward checking | CSP simulation
Same Australia map, now with forward checking.

**Question:** Repeat simulation 1 (same orders) with **forward checking**: after each assignment, remove the chosen colour from every unassigned neighbour's domain. Show the domains after each step.

Write each step on paper: which variable is chosen (and why), which value is tried, what is pruned, and every backtrack. Then compare with the answer.
:::sim
| Step | Action | Assignment after the step | Remaining domains |
|---|---|---|---|
| 1 | Choose **WA** (next in the given order) | – | WA{R,G,B} NT{R,G,B} SA{R,G,B} NSW{R,G,B} Q{R,G,B} V{R,G,B} T{R,G,B} |
| 2 | ✅ WA=R. Pruned: NT −{R}; SA −{R} | WA=R | NT{G,B} SA{G,B} NSW{R,G,B} Q{R,G,B} V{R,G,B} T{R,G,B} |
| 3 | Choose **NT** (next in the given order) | WA=R | NT{G,B} SA{G,B} NSW{R,G,B} Q{R,G,B} V{R,G,B} T{R,G,B} |
| 4 | ✅ NT=G. Pruned: SA −{G}; Q −{G} | WA=R, NT=G | SA{B} NSW{R,G,B} Q{R,B} V{R,G,B} T{R,G,B} |
| 5 | Choose **SA** (next in the given order) | WA=R, NT=G | SA{B} NSW{R,G,B} Q{R,B} V{R,G,B} T{R,G,B} |
| 6 | ✅ SA=B. Pruned: Q −{B}; NSW −{B}; V −{B} | WA=R, NT=G, SA=B | NSW{R,G} Q{R} V{R,G} T{R,G,B} |
| 7 | Choose **NSW** (next in the given order) | WA=R, NT=G, SA=B | NSW{R,G} Q{R} V{R,G} T{R,G,B} |
| 8 | ✅ NSW=R. Pruned: Q −{R}; V −{R}. 💥 **Q's domain is empty**: undo | WA=R, NT=G, SA=B, NSW=R | Q{} V{G} T{R,G,B} |
| 9 | ↩️ undo NSW=R, try the next value | WA=R, NT=G, SA=B |  |
| 10 | ✅ NSW=G. Pruned: V −{G} | WA=R, NT=G, SA=B, NSW=G | Q{R} V{R} T{R,G,B} |
| 11 | Choose **Q** (next in the given order) | WA=R, NT=G, SA=B, NSW=G | Q{R} V{R} T{R,G,B} |
| 12 | ✅ Q=R | WA=R, NT=G, SA=B, NSW=G, Q=R | V{R} T{R,G,B} |
| 13 | Choose **V** (next in the given order) | WA=R, NT=G, SA=B, NSW=G, Q=R | V{R} T{R,G,B} |
| 14 | ✅ V=R | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R | T{R,G,B} |
| 15 | Choose **T** (next in the given order) | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R | T{R,G,B} |
| 16 | ✅ T=R | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R, T=R | – |
| 17 | 🏁 **Solution found** | WA=R, NT=G, SA=B, NSW=G, Q=R, V=R, T=R |  |

**Solution:** WA = R, NT = G, SA = B, NSW = G, Q = R, V = R, T = R. Backtracks: 0.
:::end

:::problem medium | Simulation 4 · Forward checking detects a dead end early | CSP simulation
Forward checking on the 6-region map.

**Question:** Repeat simulation 2 with forward checking and show the domains after every step.

Write each step on paper: which variable is chosen (and why), which value is tried, what is pruned, and every backtrack. Then compare with the answer.
:::sim
| Step | Action | Assignment after the step | Remaining domains |
|---|---|---|---|
| 1 | Choose **A** (next in the given order) | – | A{R,G,B} B{R,G,B} C{R,G,B} D{R,G,B} E{R,G,B} F{R,G,B} |
| 2 | ✅ A=R. Pruned: B −{R}; C −{R} | A=R | B{G,B} C{G,B} D{R,G,B} E{R,G,B} F{R,G,B} |
| 3 | Choose **B** (next in the given order) | A=R | B{G,B} C{G,B} D{R,G,B} E{R,G,B} F{R,G,B} |
| 4 | ✅ B=G. Pruned: C −{G}; D −{G}; E −{G}; F −{G} | A=R, B=G | C{B} D{R,B} E{R,B} F{R,B} |
| 5 | Choose **C** (next in the given order) | A=R, B=G | C{B} D{R,B} E{R,B} F{R,B} |
| 6 | ✅ C=B. Pruned: E −{B}; F −{B} | A=R, B=G, C=B | D{R,B} E{R} F{R} |
| 7 | Choose **D** (next in the given order) | A=R, B=G, C=B | D{R,B} E{R} F{R} |
| 8 | ✅ D=R. Pruned: F −{R}. 💥 **F's domain is empty**: undo | A=R, B=G, C=B, D=R | E{R} F{} |
| 9 | ↩️ undo D=R, try the next value | A=R, B=G, C=B |  |
| 10 | ✅ D=B | A=R, B=G, C=B, D=B | E{R} F{R} |
| 11 | Choose **E** (next in the given order) | A=R, B=G, C=B, D=B | E{R} F{R} |
| 12 | ✅ E=R | A=R, B=G, C=B, D=B, E=R | F{R} |
| 13 | Choose **F** (next in the given order) | A=R, B=G, C=B, D=B, E=R | F{R} |
| 14 | ✅ F=R | A=R, B=G, C=B, D=B, E=R, F=R | – |
| 15 | 🏁 **Solution found** | A=R, B=G, C=B, D=B, E=R, F=R |  |

**Solution:** A = R, B = G, C = B, D = B, E = R, F = R. Backtracks: 0.
:::end

:::problem hard | Simulation 5 · MRV + degree + LCV + forward checking | CSP simulation
All the heuristics together on Australia.

**Question:** Solve Australia with **MRV** (ties broken by the **degree** heuristic, then by the order WA, NT, Q, NSW, V, SA, T), **LCV** value ordering and forward checking. Justify every choice.

Write each step on paper: which variable is chosen (and why), which value is tried, what is pruned, and every backtrack. Then compare with the answer.
:::sim
| Step | Action | Assignment after the step | Remaining domains |
|---|---|---|---|
| 1 | Choose **SA** (MRV: SA has the fewest legal values (3); tied with WA, NT, Q, NSW, V, T, broken by degree (SA constrains 5 unassigned). LCV order R (rules out 5), G (rules out 5), B (rules out 5)) | – | WA{R,G,B} NT{R,G,B} Q{R,G,B} NSW{R,G,B} V{R,G,B} SA{R,G,B} T{R,G,B} |
| 2 | ✅ SA=R. Pruned: WA −{R}; NT −{R}; Q −{R}; NSW −{R}; V −{R} | SA=R | WA{G,B} NT{G,B} Q{G,B} NSW{G,B} V{G,B} T{R,G,B} |
| 3 | Choose **NT** (MRV: NT has the fewest legal values (2); tied with WA, Q, NSW, V, broken by degree (NT constrains 2 unassigned). LCV order G (rules out 2), B (rules out 2)) | SA=R | WA{G,B} NT{G,B} Q{G,B} NSW{G,B} V{G,B} T{R,G,B} |
| 4 | ✅ NT=G. Pruned: WA −{G}; Q −{G} | NT=G, SA=R | WA{B} Q{B} NSW{G,B} V{G,B} T{R,G,B} |
| 5 | Choose **Q** (MRV: Q has the fewest legal values (1); tied with WA, broken by degree (Q constrains 1 unassigned). LCV order B (rules out 1)) | NT=G, SA=R | WA{B} Q{B} NSW{G,B} V{G,B} T{R,G,B} |
| 6 | ✅ Q=B. Pruned: NSW −{B} | NT=G, Q=B, SA=R | WA{B} NSW{G} V{G,B} T{R,G,B} |
| 7 | Choose **NSW** (MRV: NSW has the fewest legal values (1); tied with WA, broken by degree (NSW constrains 1 unassigned). LCV order G (rules out 1)) | NT=G, Q=B, SA=R | WA{B} NSW{G} V{G,B} T{R,G,B} |
| 8 | ✅ NSW=G. Pruned: V −{G} | NT=G, Q=B, NSW=G, SA=R | WA{B} V{B} T{R,G,B} |
| 9 | Choose **WA** (MRV: WA has the fewest legal values (1); tied with V, broken by degree (WA constrains 0 unassigned). LCV order B (rules out 0)) | NT=G, Q=B, NSW=G, SA=R | WA{B} V{B} T{R,G,B} |
| 10 | ✅ WA=B | WA=B, NT=G, Q=B, NSW=G, SA=R | V{B} T{R,G,B} |
| 11 | Choose **V** (MRV: V has the fewest legal values (1). LCV order B (rules out 0)) | WA=B, NT=G, Q=B, NSW=G, SA=R | V{B} T{R,G,B} |
| 12 | ✅ V=B | WA=B, NT=G, Q=B, NSW=G, V=B, SA=R | T{R,G,B} |
| 13 | Choose **T** (MRV: T has the fewest legal values (3). LCV order R (rules out 0), G (rules out 0), B (rules out 0)) | WA=B, NT=G, Q=B, NSW=G, V=B, SA=R | T{R,G,B} |
| 14 | ✅ T=R | WA=B, NT=G, Q=B, NSW=G, V=B, SA=R, T=R | – |
| 15 | 🏁 **Solution found** | WA=B, NT=G, Q=B, NSW=G, V=B, SA=R, T=R |  |

**Solution:** WA = B, NT = G, Q = B, NSW = G, V = B, SA = R, T = R. Backtracks: 0.
:::end

:::problem hard | Simulation 6 · 4-Queens as a CSP | CSP simulation
Variables Q1–Q4 are the columns, and each value is the row (1–4) of that column's queen. Constraint: no two queens share a row or a diagonal.

**Question:** Solve 4-Queens with forward checking, variables in order Q1, Q2, Q3, Q4, rows tried in increasing order. Show the domains after each step.

Write each step on paper: which variable is chosen (and why), which value is tried, what is pruned, and every backtrack. Then compare with the answer.
:::sim
| Step | Action | Assignment after the step | Remaining domains |
|---|---|---|---|
| 1 | Choose **Q1** (next in the given order) | – | Q1{1,2,3,4} Q2{1,2,3,4} Q3{1,2,3,4} Q4{1,2,3,4} |
| 2 | ✅ Q1=1. Pruned: Q2 −{1,2}; Q3 −{1,3}; Q4 −{1,4} | Q1=1 | Q2{3,4} Q3{2,4} Q4{2,3} |
| 3 | Choose **Q2** (next in the given order) | Q1=1 | Q2{3,4} Q3{2,4} Q4{2,3} |
| 4 | ✅ Q2=3. Pruned: Q3 −{2,4}; Q4 −{3}. 💥 **Q3's domain is empty**: undo | Q1=1, Q2=3 | Q3{} Q4{2} |
| 5 | ↩️ undo Q2=3, try the next value | Q1=1 |  |
| 6 | ✅ Q2=4. Pruned: Q3 −{4}; Q4 −{2} | Q1=1, Q2=4 | Q3{2} Q4{3} |
| 7 | Choose **Q3** (next in the given order) | Q1=1, Q2=4 | Q3{2} Q4{3} |
| 8 | ✅ Q3=2. Pruned: Q4 −{3}. 💥 **Q4's domain is empty**: undo | Q1=1, Q2=4, Q3=2 | Q4{} |
| 9 | ↩️ undo Q3=2, try the next value | Q1=1, Q2=4 |  |
| 10 | ⏪ **Q3 has no values left: backtrack** | Q1=1, Q2=4 |  |
| 11 | ↩️ undo Q2=4, try the next value | Q1=1 |  |
| 12 | ⏪ **Q2 has no values left: backtrack** | Q1=1 |  |
| 13 | ↩️ undo Q1=1, try the next value | – |  |
| 14 | ✅ Q1=2. Pruned: Q2 −{1,2,3}; Q3 −{2,4}; Q4 −{2} | Q1=2 | Q2{4} Q3{1,3} Q4{1,3,4} |
| 15 | Choose **Q2** (next in the given order) | Q1=2 | Q2{4} Q3{1,3} Q4{1,3,4} |
| 16 | ✅ Q2=4. Pruned: Q3 −{3}; Q4 −{4} | Q1=2, Q2=4 | Q3{1} Q4{1,3} |
| 17 | Choose **Q3** (next in the given order) | Q1=2, Q2=4 | Q3{1} Q4{1,3} |
| 18 | ✅ Q3=1. Pruned: Q4 −{1} | Q1=2, Q2=4, Q3=1 | Q4{3} |
| 19 | Choose **Q4** (next in the given order) | Q1=2, Q2=4, Q3=1 | Q4{3} |
| 20 | ✅ Q4=3 | Q1=2, Q2=4, Q3=1, Q4=3 | – |
| 21 | 🏁 **Solution found** | Q1=2, Q2=4, Q3=1, Q4=3 |  |

**Solution:** Q1 = 2, Q2 = 4, Q3 = 1, Q4 = 3. Backtracks: 2.
:::end

:::problem medium | Simulation 7 · AC-3 on a numeric CSP | AC-3
Variables X, Y, Z with domains {1, 2, 3}. Constraints: **X < Y** and **Y < Z**.

**Question:** Run AC-3. Start with the queue of all arcs (X, Y), (Y, X), (Y, Z), (Z, Y) and show every arc processed and every value removed.

Remember (slide 37): processing arc (Xi, Xj) removes the values of **Xi** that have **no supporting value** in Xj. If Xi lost a value, add the arc (Xk, Xi) for every neighbour Xk of Xi (arcs already waiting in the queue aren't added twice).
:::sim
| Step | Arc popped | Values removed from the left variable | Its domain now | Arcs added back to the queue |
|---|---|---|---|---|
| 1 | (X, Y) | 3 | {1, 2} | – |
| 2 | (Y, X) | 1 | {2, 3} | (X, Y) |
| 3 | (Y, Z) | 3 | {2} | – |
| 4 | (Z, Y) | 1, 2 | {3} | (Y, Z) |
| 5 | (X, Y) | 2 | {1} | (Y, X) |
| 6 | (Y, Z) | – | {2} | – |
| 7 | (Y, X) | – | {2} | – |

**Result:** X = {1}, Y = {2}, Z = {3}. Every domain is a single value, so AC-3 alone solved it: X = 1, Y = 2, Z = 3.
:::end

:::problem hard | Simulation 8 · AC-3 detects what forward checking misses | AC-3
Australia with **WA = R** and **Q = G** already assigned (their domains are {R} and {G}). Forward checking leaves NT = {B} and SA = {B}, two neighbours with only blue left, and it doesn't notice the problem.

**Question:** Run AC-3 starting with all arcs (in the order WA, NT, Q, NSW, V, SA, T, each with its neighbours) and show that it finds the inconsistency.
:::sim
| Step | Arc popped | Values removed from the left variable | Its domain now | Arcs added back to the queue |
|---|---|---|---|---|
| 1 | (WA, NT) | – | {R} | – |
| 2 | (WA, SA) | – | {R} | – |
| 3 | (NT, WA) | R | {G, B} | (WA, NT) |
| 4 | (NT, SA) | – | {G, B} | – |
| 5 | (NT, Q) | G | {B} | – |
| 6 | (Q, NT) | – | {G} | – |
| 7 | (Q, SA) | – | {G} | – |
| 8 | (Q, NSW) | – | {G} | – |
| 9 | (NSW, SA) | – | {R, G, B} | – |
| 10 | (NSW, Q) | G | {R, B} | (Q, NSW) |
| 11 | (NSW, V) | – | {R, B} | – |
| 12 | (V, SA) | – | {R, G, B} | – |
| 13 | (V, NSW) | – | {R, G, B} | – |
| 14 | (SA, WA) | R | {G, B} | (WA, SA), (NT, SA), (Q, SA), (NSW, SA), (V, SA) |
| 15 | (SA, NT) | B | {G} | – |
| 16 | (SA, Q) | G | {} | – |
| | 💥 **SA's domain is empty: no solution** | | | |

AC-3 proves that **no solution exists with WA = R and Q = G**, before any further search. That's why maintaining arc consistency (MAC) prunes more than forward checking.
:::end

## Formulation practice

:::problem basic | Formulate map colouring | formulation
Formulate colouring the regions A–E (A borders B and C, B borders C and D, C borders D and E, D borders E) with 3 colours as a CSP, and draw its constraint graph.
:::answer
**Variables:** A, B, C, D, E. **Domains:** {R, G, B} each. **Constraints:** A ≠ B, A ≠ C, B ≠ C, B ≠ D, C ≠ D, C ≠ E, D ≠ E (binary "different colour" constraints). **Constraint graph:** one node per region and one edge per constraint listed.
:::end

:::problem medium | Formulate 4-Queens | formulation
:::answer
**Variables:** Q₁, Q₂, Q₃, Q₄ (the queen in each column). **Domains:** {1, 2, 3, 4} (its row). **Constraints**, for every pair i < j: Qᵢ ≠ Qⱼ (different rows) and \|Qᵢ − Qⱼ\| ≠ j − i (different diagonals). Putting one queen per column builds the column constraint into the formulation.
:::end

:::problem hard | Formulate SEND + MORE = MONEY | formulation
:::answer
**Variables:** S, E, N, D, M, O, R, Y and carries C₁, C₂, C₃, C₄. **Domains:** letters 0–9 (S, M ≠ 0), carries {0, 1}. **Constraints:** Alldiff(S, E, N, D, M, O, R, Y);
D + E = Y + 10·C₁; C₁ + N + R = E + 10·C₂; C₂ + E + O = N + 10·C₃; C₃ + S + M = O + 10·C₄; C₄ = M. (The solution is 9567 + 1085 = 10652.)
:::end

## Pseudocode practice

:::problem basic | Write the backtracking pseudocode from memory | pseudocode
:::answer
See section 2 (the SOLVE version). Markers look for: a recursive function that takes the current assignment; return it when it's complete; pick an unassigned variable; loop over its values; check consistency; recurse with var = val added and return the result if it isn't failure; and return failure after the loop. If you use the slide's style (`add` to a shared assignment), you must also `remove {var = value}` after a failed recursive call.
:::end

:::problem medium | Find the 3 errors in this backtracking pseudocode | pseudocode, error finding
```pseudo
BACKTRACK(assignment, csp):
    var ← SELECT-UNASSIGNED-VARIABLE(csp, assignment)
    for each value in ORDER-DOMAIN-VALUES(var, assignment, csp):
        add {var = value} to assignment
        result ← BACKTRACK(assignment, csp)
        if result ≠ failure: return result
    return failure
```
:::answer
1. **No base case:** it must start with `if assignment is complete: return assignment`, or it never stops.
2. **No consistency check:** a value must only be added `if value is consistent with assignment`.
3. **No undo:** after a failed recursive call it must `remove {var = value} from assignment` before trying the next value. Otherwise the old value stays and every later choice is wrong.
:::end

:::problem medium | Fill in the blanks (AC-3, slide version) | pseudocode
```pseudo
function AC-3(csp)
    queue ← all the ______ in csp
    while queue is not empty do
        (Xi, Xj) ← REMOVE-FIRST(queue)
        if RM-INCONSISTENT-VALUES(______, ______) then
            for each Xk in NEIGHBORS[______] do
                add (______, ______) to queue

function RM-INCONSISTENT-VALUES(Xi, Xj)
    removed ← ______
    for each x in DOMAIN[Xi] do
        if no value y in DOMAIN[______] allows (x, y) to satisfy the constraint
            then delete ______ from DOMAIN[Xi];  removed ← ______
    return removed
```
:::answer
`arcs` · `Xi`, `Xj` · `Xi` · `Xk`, `Xi` · `false` · `Xj` · `x` · `true`
:::end

:::problem medium | Why does AC-3 re-add (Xk, Xi) after Xi loses a value? | theory
:::answer
Arc (Xk, Xi) was consistent because each value of Xk had a supporting value in Xi. If one of those supports was the value just deleted from Xi, some value of Xk may now have **no support**, so the arc has to be checked again. Arcs pointing *out* of Xi don't need re-checking, because Xi only got smaller.
:::end

## Short theory questions

:::problem basic | Why is backtracking better than generate-and-test? | theory
:::answer
Generate-and-test builds **complete** assignments (dⁿ of them) and only then checks them. Backtracking checks constraints **after every single assignment**, so it abandons a partial assignment as soon as it breaks a constraint, cutting off whole subtrees of the search space at once.
:::end

:::problem basic | Define MRV, degree and LCV in one line each | theory
:::answer
**MRV:** choose the variable with the fewest legal values left. **Degree:** among ties, choose the variable involved in the most constraints with unassigned variables. **LCV:** try first the value that removes the fewest options from the neighbours' domains.
:::end

:::problem medium | Why is MRV "fail-first" but LCV "fail-last"? | theory
:::answer
Every variable must get a value eventually, so it's best to find out quickly if a partial assignment is doomed: pick the most constrained variable (fail first). But only **one** value per variable needs to work, so try the value most likely to lead to a solution first (fail last).
:::end

:::problem medium | What does forward checking miss that AC-3 catches? | theory
:::answer
Forward checking only removes values from the **neighbours of the variable just assigned**. It doesn't check constraints *between* two unassigned variables. In Australia after WA = R and Q = G, FC leaves NT = {B} and SA = {B}. Both are non-empty, but NT and SA are neighbours and can't both be blue. AC-3 checks the arc (NT, SA), empties a domain, and reports the failure immediately (simulation 8).
:::end

:::problem hard | Arc consistency: is a CSP solved once every arc is consistent? | theory
:::answer
**No.** Arc consistency only guarantees that each value has *some* support on each single constraint. Example: three mutually adjacent regions with only two colours {R, G}: every arc is consistent (each R has a G across every edge), yet no solution exists. AC-3 reduces domains, and backtracking is still needed (unless every domain becomes a single value, as in simulation 7).
:::end

:::problem hard | Complexity of backtracking and of AC-3 | theory
:::answer
Backtracking: worst case **O(dⁿ)** (d values, n variables), since it may try every combination. Heuristics and inference shrink it dramatically in practice. AC-3: **O(c·d³)** for c binary constraints. Tree-structured CSPs can be solved in O(n·d²).
:::end
