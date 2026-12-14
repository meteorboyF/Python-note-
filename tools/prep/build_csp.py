"""Generate content/prep-csp.md: CSP theory/pseudocode + simulations whose
answer tables are COMPUTED by the solver below (so they are always right).

    python tools/prep/build_csp.py
"""
import copy, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

NE = lambda a, b, x, y: x != y                    # map colouring: neighbours differ


class CSP:
    def __init__(self, variables, domain, edges, cons=NE):
        self.vars = list(variables)
        self.dom = {v: list(domain) if not isinstance(domain, dict) else list(domain[v]) for v in self.vars}
        self.nb = {v: [] for v in self.vars}
        for a, b in edges:
            self.nb[a].append(b)
            self.nb[b].append(a)
        self.cons = cons

    def ok(self, a, b, x, y):
        return self.cons(a, b, x, y)


def fmt_doms(doms, assign, order):
    return " ".join(f"{v}{{{','.join(map(str, doms[v]))}}}" for v in order if v not in assign) or "–"


def fmt_assign(assign, order):
    return ", ".join(f"{v}={assign[v]}" for v in order if v in assign) or "–"


def solve(csp, var_order="static", val_order="static", inference="none", limit=120):
    rows = []

    def select(assign, doms):
        un = [v for v in csp.vars if v not in assign]
        if var_order == "static":
            return un[0], "next in the given order"
        deg = lambda v: sum(1 for n in csp.nb[v] if n not in assign)
        best = min(un, key=lambda v: (len(doms[v]), -deg(v) if var_order == "mrv-degree" else 0, csp.vars.index(v)))
        tied = [v for v in un if len(doms[v]) == len(doms[best])]
        why = f"MRV: {best} has the fewest legal values ({len(doms[best])})"
        if len(tied) > 1:
            why += f"; tied with {', '.join(t for t in tied if t != best)}" + (f", broken by degree ({best} constrains {deg(best)} unassigned)" if var_order == "mrv-degree" else ", broken by order")
        return best, why

    def values(var, assign, doms):
        if val_order == "static":
            return list(doms[var]), ""
        un_nb = [n for n in csp.nb[var] if n not in assign]
        cost = {x: sum(1 for n in un_nb for y in doms[n] if not csp.ok(var, n, x, y)) for x in doms[var]}
        order = sorted(doms[var], key=lambda x: (cost[x], doms[var].index(x)))
        return order, "LCV order " + ", ".join(f"{x} (rules out {cost[x]})" for x in order)

    def revise(doms, xi, xj):
        removed = [x for x in doms[xi] if not any(csp.ok(xi, xj, x, y) for y in doms[xj])]
        doms[xi] = [x for x in doms[xi] if x not in removed]
        return removed

    def ac3(doms, assign, queue):
        while queue:
            xi, xj = queue.pop(0)
            rem = revise(doms, xi, xj)
            if rem:
                if not doms[xi]:
                    return xi
                queue += [(xk, xi) for xk in csp.nb[xi] if xk != xj and xk not in assign]
        return None

    def bt(assign, doms):
        if len(rows) > limit:
            return None
        if len(assign) == len(csp.vars):
            rows.append(("solution", dict(assign)))
            return dict(assign)
        var, why = select(assign, doms)
        order, lcv = values(var, assign, doms)
        rows.append(("select", var, why + (". " + lcv if lcv else ""), dict(assign), copy.deepcopy(doms)))
        for x in order:
            bad = [n for n in csp.nb[var] if n in assign and not csp.ok(var, n, x, assign[n])]
            if bad:
                rows.append(("conflict", var, x, bad, dict(assign), copy.deepcopy(doms)))
                continue
            assign[var] = x
            nd = copy.deepcopy(doms)
            nd[var] = [x]
            pruned, fail = {}, None
            if inference == "fc":
                for n in csp.nb[var]:
                    if n in assign:
                        continue
                    keep = [y for y in nd[n] if csp.ok(var, n, x, y)]
                    if len(keep) < len(nd[n]):
                        pruned[n] = [y for y in nd[n] if y not in keep]
                    nd[n] = keep
                    if not keep and fail is None:
                        fail = n
            elif inference == "mac":
                before = copy.deepcopy(nd)
                fail = ac3(nd, assign, [(n, var) for n in csp.nb[var] if n not in assign])
                pruned = {n: [y for y in before[n] if y not in nd[n]] for n in csp.vars if n not in assign and len(nd[n]) < len(before[n])}
            rows.append(("assign", var, x, pruned, fail, dict(assign), copy.deepcopy(nd)))
            if fail is None:
                r = bt(assign, nd)
                if r:
                    return r
            del assign[var]
            rows.append(("undo", var, x, dict(assign)))
        rows.append(("backtrack", var, dict(assign)))
        return None

    result = bt({}, copy.deepcopy(csp.dom))
    return rows, result


def table(csp, rows, show_doms):
    out = ["| Step | Action | Assignment after the step |" + (" Remaining domains |" if show_doms else ""),
           "|---|---|---|" + ("---|" if show_doms else "")]
    k = 0
    for r in rows:
        k += 1
        if r[0] == "select":
            _, v, why, a, d = r
            act = f"Choose **{v}** ({why})"
            asg, doms = a, d
        elif r[0] == "conflict":
            _, v, x, bad, a, d = r
            act = f"Try {v}={x}: ❌ conflicts with " + ", ".join(f"{n}={a[n]}" for n in bad)
            asg, doms = a, d
        elif r[0] == "assign":
            _, v, x, pruned, fail, a, d = r
            act = f"✅ {v}={x}"
            if pruned:
                act += ". Pruned: " + "; ".join(f"{n} −{{{','.join(map(str, p))}}}" for n, p in pruned.items())
            if fail:
                act += f". 💥 **{fail}'s domain is empty**: undo"
            asg, doms = a, d
        elif r[0] == "undo":
            _, v, x, a = r
            act = f"↩️ undo {v}={x}, try the next value"
            asg, doms = a, None
        elif r[0] == "backtrack":
            _, v, a = r
            act = f"⏪ **{v} has no values left: backtrack**"
            asg, doms = a, None
        else:
            act = "🏁 **Solution found**"
            asg, doms = r[1], None
        line = f"| {k} | {act} | {fmt_assign(asg, csp.vars)} |"
        if show_doms:
            line += f" {fmt_doms(doms, asg, csp.vars) if doms else ''} |"
        out.append(line)
    return "\n".join(out)


def ac3_trace(csp, title_assign=None):
    doms = copy.deepcopy(csp.dom)
    queue = [(a, b) for a in csp.vars for b in csp.nb[a]]
    rows = ["| Step | Arc popped | Values removed from the left variable | Its domain now | Arcs added back to the queue |", "|---|---|---|---|---|"]
    k = 0
    while queue and k < 80:
        k += 1
        xi, xj = queue.pop(0)
        rem = [x for x in doms[xi] if not any(csp.ok(xi, xj, x, y) for y in doms[xj])]
        doms[xi] = [x for x in doms[xi] if x not in rem]
        added = []
        if rem and doms[xi]:
            added = [(xk, xi) for xk in csp.nb[xi]]                 # slide 37: every neighbour of Xi
            added = [a for a in added if a not in queue]
            queue += added
        rows.append(f"| {k} | ({xi}, {xj}) | {', '.join(map(str, rem)) or '–'} | {{{', '.join(map(str, doms[xi]))}}} | {', '.join(f'({a}, {b})' for a, b in added) or '–'} |")
        if not doms[xi]:
            rows.append(f"| | 💥 **{xi}'s domain is empty: no solution** | | | |")
            break
    return "\n".join(rows), doms


AUS_V = ["WA", "NT", "Q", "NSW", "V", "SA", "T"]
AUS_E = [("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "Q"), ("SA", "Q"), ("SA", "NSW"), ("SA", "V"), ("Q", "NSW"), ("NSW", "V")]
AUS_POS = "WA 0 3  NT 2 5  SA 3 2.6  Q 4.4 5  NSW 5 2.6  V 3.8 0.4  T 4.8 -1"
AUS_ORDER = ["WA", "NT", "SA", "NSW", "Q", "V", "T"]
MAP5_V = ["A", "B", "C", "D", "E", "F"]
MAP5_E = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("B", "E"), ("B", "F"), ("C", "E"), ("C", "F"), ("D", "F")]
MAP5_POS = "A 0 2  B 2 4  C 2 0  D 4.5 5  E 4 0.6  F 5 2.6"


def widget(vars_, dom, edges, pos):
    return f":::widget csp-map\nvars: {' '.join(vars_)}\ndomain: {' '.join(dom)}\nedges: {' '.join(a + '-' + b for a, b in edges)}\npos: {pos}\n:::\n"


def sim(k, title, intro, question, csp, opts, wid, level):
    rows, res = solve(csp, **opts)
    show = opts.get("inference", "none") != "none"
    out = [f":::problem {level} | Simulation {k} · {title} | CSP simulation", intro + "\n", f"**Question:** {question}\n",
           "Write each step on paper: which variable is chosen (and why), which value is tried, what is pruned, and every backtrack. Then compare with the answer.",
           ":::sim", table(csp, rows, show), ""]
    if res:
        out.append("**Solution:** " + ", ".join(f"{v} = {res[v]}" for v in csp.vars) + f". Backtracks: {sum(1 for r in rows if r[0] == 'backtrack')}.")
    out.append(":::end\n")
    if wid:
        out.append(wid)
    return "\n".join(out), rows


def queens_csp(n):
    cols = [f"Q{i}" for i in range(1, n + 1)]
    edges = [(cols[i], cols[j]) for i in range(n) for j in range(i + 1, n)]
    def cons(a, b, x, y):
        i, j = int(a[1:]), int(b[1:])
        return x != y and abs(x - y) != abs(i - j)
    return CSP(cols, list(range(1, n + 1)), edges, cons)


if __name__ == "__main__":
    stats = []
    parts = [open(os.path.join(HERE, "csp_head.md")).read().strip(), "\n## Simulation practice (answers computed by a solver)\n",
             "For the map problems, the simulator under the problem is preloaded with the same map. Set the same options and step through it.\n"]
    aus = lambda: CSP(AUS_ORDER, "RGB", AUS_E)
    aus_mrv = lambda: CSP(AUS_V, "RGB", AUS_E)
    map5 = lambda: CSP(MAP5_V, "RGB", MAP5_E)
    W_AUS, W5 = widget(AUS_ORDER, "RGB", AUS_E, AUS_POS), widget(MAP5_V, "RGB", MAP5_E, MAP5_POS)
    specs = [
        ("Plain backtracking (Australia)", "Colour the map of Australia with R, G, B so that neighbours differ.",
         "Use plain backtracking with variable order **WA, NT, SA, NSW, Q, V, T** and value order R, G, B. Show every assignment, conflict and backtrack.",
         aus(), dict(), W_AUS, "basic"),
        ("Plain backtracking on a 6-region map", "A map where the fixed order walks into dead ends twice.",
         "Colour regions A–F (edges A–B, A–C, B–C, B–D, B–E, B–F, C–E, C–F, D–F) with R, G, B using plain backtracking, order A, B, C, D, E, F and values R, G, B.",
         map5(), dict(), W5, "basic"),
        ("Forward checking", "Same Australia map, now with forward checking.",
         "Repeat simulation 1 (same orders) with **forward checking**: after each assignment, remove the chosen colour from every unassigned neighbour's domain. Show the domains after each step.",
         aus(), dict(inference="fc"), None, "medium"),
        ("Forward checking detects a dead end early", "Forward checking on the 6-region map.",
         "Repeat simulation 2 with forward checking and show the domains after every step.",
         map5(), dict(inference="fc"), None, "medium"),
        ("MRV + degree + LCV + forward checking", "All the heuristics together on Australia.",
         "Solve Australia with **MRV** (ties broken by the **degree** heuristic, then by the order WA, NT, Q, NSW, V, SA, T), **LCV** value ordering and forward checking. Justify every choice.",
         aus_mrv(), dict(var_order="mrv-degree", val_order="lcv", inference="fc"), None, "hard"),
        ("4-Queens as a CSP", "Variables Q1–Q4 are the columns, and each value is the row (1–4) of that column's queen. Constraint: no two queens share a row or a diagonal.",
         "Solve 4-Queens with forward checking, variables in order Q1, Q2, Q3, Q4, rows tried in increasing order. Show the domains after each step.",
         queens_csp(4), dict(inference="fc"), None, "hard"),
    ]
    # slide 28: forward checking table for a GIVEN sequence of assignments
    order = ["WA", "NT", "Q", "NSW", "V", "SA", "T"]
    c = CSP(order, "RGB", AUS_E)
    doms = {v: list("RGB") for v in order}
    rows = ["| | " + " | ".join(order) + " |", "|---|" + "---|" * len(order), "| Domains | " + " | ".join("".join(doms[v]) for v in order) + " |"]
    assigned, wipe = {}, None
    for var, val in (("WA", "R"), ("Q", "G"), ("V", "B")):
        assigned[var] = val
        doms[var] = [val]
        for n in c.nb[var]:
            if n not in assigned:
                doms[n] = [x for x in doms[n] if x != val]
                if not doms[n] and not wipe:
                    wipe = (n, var)
        rows.append(f"| After {var} = {val} | " + " | ".join((f"**({doms[v][0]})**" if v in assigned else ("".join(doms[v]) or "∅ 💥")) for v in order) + " |")
    parts.append(":::problem basic | Slide 28 · Forward checking table (WA = R, then Q = G, then V = B) | forward checking\n"
                 "This is the exact example from your slides. Fill in the table of remaining domains after each assignment, then say what forward checking does next.\n"
                 ":::sim\nAfter each assignment, cross the assigned colour off every **unassigned neighbour**:\n\n" + "\n".join(rows) +
                 f"\n\n- After WA = R: NT and SA lose R.\n- After Q = G: NT, SA and NSW lose G, so NT = {{B}} and SA = {{B}}. (They're neighbours and can't both be blue, but FC doesn't notice. AC-3 would, see simulation 8.)\n"
                 f"- After V = B: SA and NSW lose B, so **{wipe[0]}'s domain is empty**. Forward checking stops here and **backtracks** (undo V = B and try V's next value), without assigning anything else.\n:::end\n")
    for k, (t, intro, q, c, o, w, lvl) in enumerate(specs, 1):
        md, rows = sim(k, t, intro, q, c, o, w, lvl)
        parts.append(md)
        stats.append((t, len(rows), sum(1 for r in rows if r[0] == "backtrack")))

    # AC-3 simulations

    lt = lambda a, b, x, y: (x < y) if (a, b) in (("X", "Y"), ("Y", "Z")) else (x > y)
    num = CSP(["X", "Y", "Z"], [1, 2, 3], [("X", "Y"), ("Y", "Z")], lt)
    tab, d = ac3_trace(num)
    parts.append(":::problem medium | Simulation 7 · AC-3 on a numeric CSP | AC-3\nVariables X, Y, Z with domains {1, 2, 3}. Constraints: **X < Y** and **Y < Z**.\n\n**Question:** Run AC-3. Start with the queue of all arcs (X, Y), (Y, X), (Y, Z), (Z, Y) and show every arc processed and every value removed.\n\nRemember (slide 37): processing arc (Xi, Xj) removes the values of **Xi** that have **no supporting value** in Xj. If Xi lost a value, add the arc (Xk, Xi) for every neighbour Xk of Xi (arcs already waiting in the queue aren't added twice).\n:::sim\n" + tab + f"\n\n**Result:** " + ", ".join(f"{v} = {{{', '.join(map(str, d[v]))}}}" for v in num.vars) + ". Every domain is a single value, so AC-3 alone solved it: X = 1, Y = 2, Z = 3.\n:::end\n")

    a3 = CSP(AUS_V, {**{v: list("RGB") for v in AUS_V}, "WA": ["R"], "Q": ["G"]}, AUS_E)
    tab, d = ac3_trace(a3)
    parts.append(":::problem hard | Simulation 8 · AC-3 detects what forward checking misses | AC-3\nAustralia with **WA = R** and **Q = G** already assigned (their domains are {R} and {G}). Forward checking leaves NT = {B} and SA = {B}, two neighbours with only blue left, and it doesn't notice the problem.\n\n**Question:** Run AC-3 starting with all arcs (in the order WA, NT, Q, NSW, V, SA, T, each with its neighbours) and show that it finds the inconsistency.\n:::sim\n" + tab + "\n\nAC-3 proves that **no solution exists with WA = R and Q = G**, before any further search. That's why maintaining arc consistency (MAC) prunes more than forward checking.\n:::end\n")
    parts.append(open(os.path.join(HERE, "csp_tail.md")).read().strip())
    open(os.path.join(ROOT, "content", "prep-csp.md"), "w").write("\n".join(parts) + "\n")
    for s in stats:
        print(s)
