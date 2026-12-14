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
