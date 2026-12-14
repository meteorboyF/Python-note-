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

## 2. Backtracking search: the pseudocode to memorise

```text
BACKTRACKING-SEARCH(csp):
    return BACKTRACK({}, csp)

BACKTRACK(assignment, csp):
    if assignment is complete: return assignment
    var ← SELECT-UNASSIGNED-VARIABLE(csp, assignment)          # e.g. MRV
    for each value in ORDER-DOMAIN-VALUES(var, assignment, csp):   # e.g. LCV
        if value is consistent with assignment:
            add {var = value} to assignment
            inferences ← INFERENCE(csp, var, value)            # e.g. forward checking / AC-3
            if inferences ≠ failure:
                add inferences to assignment
                result ← BACKTRACK(assignment, csp)
                if result ≠ failure: return result
            remove {var = value} and inferences from assignment
    return failure                                            # → the caller tries its next value
```

It's **depth-first search** that assigns **one variable per level**, checks constraints **as soon as a value is assigned**, and **undoes** the last choice when it gets stuck.

:::tip What the three hooks do
- **SELECT-UNASSIGNED-VARIABLE:** *which variable next?* → MRV, ties broken by degree.
- **ORDER-DOMAIN-VALUES:** *which value first?* → LCV.
- **INFERENCE:** *what can we cross out now?* → forward checking or AC-3 (MAC).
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

## 4. Inference: forward checking and arc consistency

**Forward checking (FC):** after assigning `X = v`, delete from every **unassigned neighbour** Y's domain the values that conflict with `v`. If some domain becomes **empty**, this assignment fails at once: undo it.

```text
FORWARD-CHECK(csp, X, v):
    for each unassigned neighbour Y of X:
        for each value w in D(Y):
            if (X = v, Y = w) breaks a constraint: remove w from D(Y)
        if D(Y) is empty: return failure
    return success
```

**Arc consistency:** the arc (Xᵢ, Xⱼ) is consistent if **every** value of Xᵢ has **some** value in Xⱼ that satisfies the constraint (a "support").

```text
AC-3(csp):
    queue ← all arcs (Xi, Xj) in csp
    while queue is not empty:
        (Xi, Xj) ← remove the first arc from queue
        if REVISE(csp, Xi, Xj):
            if D(Xi) is empty: return false                 # inconsistency found
            for each Xk in neighbours(Xi) − {Xj}:
                add (Xk, Xi) to queue
    return true

REVISE(csp, Xi, Xj):
    revised ← false
    for each x in D(Xi):
        if no value y in D(Xj) satisfies the constraint between Xi = x and Xj = y:
            delete x from D(Xi)
            revised ← true
    return revised
```

- AC-3's complexity is **O(c·d³)**: c arcs, each added back at most d times, and REVISE costs O(d²).
- **MAC** (maintaining arc consistency) runs AC-3 after **every** assignment, starting with the arcs (Y, X) for X's unassigned neighbours Y. It detects more failures than forward checking.
- **FC vs AC-3:** forward checking only looks one step ahead (from the variable just assigned to its neighbours). AC-3 keeps propagating: a change to Y's domain is passed on to Y's neighbours, and so on. Simulation 8 shows a failure that FC misses.

## 5. Try it: the CSP simulator

Pick the variable order, the value order and the inference, then step through the search. The narration says why each variable and value was chosen, the domain table shows what forward checking or AC-3 removed, and each backtrack is shown.

:::widget csp-map
vars: WA NT Q NSW V SA T
domain: R G B
edges: WA-NT WA-SA NT-SA NT-Q SA-Q SA-NSW SA-V Q-NSW NSW-V
pos: WA 0 3  NT 2 5  SA 3 2.6  Q 4.4 5  NSW 5 2.6  V 3.8 0.4  T 4.8 -1
:::
