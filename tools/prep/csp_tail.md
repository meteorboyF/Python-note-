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
