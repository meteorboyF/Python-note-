"""Generate content/prep-astar.md: A* pseudocode + exam-style simulations whose
answer tables are COMPUTED here (so they are always right).

    python tools/prep/build_astar.py
"""
import heapq, itertools, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# name: (pos for drawing, h), edges (directed), start, goal, question notes
GRAPHS = [
    dict(name="Warm-up", note="A small graph where the heuristic is admissible and consistent.",
         nodes={"S": (0, 2, 5), "A": (2, 4, 4), "B": (2, 0, 2), "C": (4, 2, 1), "G": (6, 2, 0)},
         edges=[("S", "A", 1), ("S", "B", 4), ("A", "B", 2), ("A", "C", 5), ("B", "C", 2), ("C", "G", 3)],
         start="S", goal="G"),
    dict(name="Two routes to the goal", note="The goal is pushed twice: watch why A* waits before stopping.",
         nodes={"S": (0, 2, 3), "A": (2, 4, 1), "B": (2, 0, 4), "D": (4, 0, 3), "G": (6, 2, 0)},
         edges=[("S", "A", 2), ("S", "B", 1), ("A", "G", 9), ("B", "D", 2), ("D", "G", 3)],
         start="S", goal="G"),
    dict(name="A cheaper path found later", note="A node is reached again with a smaller g.",
         nodes={"S": (0, 2, 5), "A": (2, 4, 4), "B": (2, 0, 3), "C": (4, 2, 2), "G": (6, 2, 0)},
         edges=[("S", "A", 1), ("S", "B", 3), ("A", "C", 4), ("B", "C", 1), ("C", "G", 2), ("A", "B", 1)],
         start="S", goal="G"),
    dict(name="An inadmissible heuristic", note="h overestimates at one node, and A* returns a path that is NOT the cheapest.",
         nodes={"S": (0, 2, 5), "A": (2, 4, 9), "B": (2, 0, 3), "G": (4, 2, 0)},
         edges=[("S", "A", 1), ("S", "B", 2), ("A", "G", 2), ("B", "G", 5)],
         start="S", goal="G"),
    dict(name="Admissible but inconsistent", note="Admissible everywhere, but not consistent. Compare the two versions of A*.",
         nodes={"S": (0, 2, 4), "A": (2, 4, 1), "B": (2, 0, 5), "C": (4, 2, 1), "G": (6, 2, 0)},
         edges=[("S", "A", 1), ("S", "B", 2), ("A", "C", 4), ("B", "C", 1), ("C", "G", 4)],
         start="S", goal="G"),
    dict(name="Romania style (bigger)", note="Eight cities and a typical exam-size graph.",
         nodes={"S": (0, 3, 10), "A": (2, 5, 8), "B": (2, 1, 7), "C": (4, 6, 6), "D": (4, 3, 4),
                "E": (5, 0, 5), "F": (7, 4, 2), "G": (9, 3, 0)},
         edges=[("S", "A", 3), ("S", "B", 2), ("A", "C", 4), ("A", "D", 3), ("B", "D", 5), ("B", "E", 6),
                ("C", "F", 5), ("D", "F", 4), ("D", "E", 2), ("E", "G", 7), ("F", "G", 3)],
         start="S", goal="G"),
    dict(name="A dead end", note="One branch looks great but never reaches the goal.",
         nodes={"S": (0, 2, 5), "A": (2, 4, 2), "X": (4, 5, 1), "B": (2, 0, 4), "C": (4, 1, 2), "G": (6, 2, 0)},
         edges=[("S", "A", 1), ("A", "X", 1), ("S", "B", 2), ("B", "C", 2), ("C", "G", 2)],
         start="S", goal="G"),
    dict(name="Ties broken alphabetically", note="Several states share the same f. Use the stated tie-break rule.",
         nodes={"S": (0, 2, 4), "A": (2, 4, 3), "B": (2, 0, 3), "C": (4, 3, 2), "D": (4, 1, 2), "G": (6, 2, 0)},
         edges=[("S", "A", 1), ("S", "B", 1), ("A", "C", 2), ("B", "D", 2), ("C", "G", 2), ("D", "G", 2)],
         start="S", goal="G"),
]


def fmt(x):
    return str(int(x)) if float(x).is_integer() else f"{x:.2f}"


def search(G, mode="astar", closed=False):
    """Returns (events, result). mode: astar (f=g+h), ucs (f=g), greedy (f=h).
    Tie-break: smaller f, then alphabetical node name, then earlier push."""
    h = {n: v[2] for n, v in G["nodes"].items()}
    adj = {n: [] for n in G["nodes"]}
    for a, b, c in G["edges"]:
        adj[a].append((b, c))
    pri = (lambda g, n: g + h[n]) if mode == "astar" else (lambda g, n: g) if mode == "ucs" else (lambda g, n: h[n])
    tie = itertools.count()
    q = [(pri(0, G["start"]), G["start"], next(tie), 0, [G["start"]])]
    expanded, events = [], []
    while q and len(events) < 60:
        f, n, _, g, path = heapq.heappop(q)
        ev = dict(pop=(n, g, f, path), pushed=[], skipped=[])
        if n == G["goal"]:
            ev["goal"] = True
            ev["fringe"] = sorted(q)
            events.append(ev)
            return events, (path, g), expanded
        if closed and n in expanded:
            ev["dup"] = True
            ev["fringe"] = sorted(q)
            events.append(ev)
            continue
        expanded.append(n)
        for m, c in adj[n]:
            if closed and m in expanded:
                ev["skipped"].append(m)
                continue
            g2 = g + c
            heapq.heappush(q, (pri(g2, m), m, next(tie), g2, path + [m]))
            ev["pushed"].append((m, g2, pri(g2, m)))
        ev["fringe"] = sorted(q)
        events.append(ev)
    return events, None, expanded


def pq_search(G):
    """The short exam pseudocode exactly: heap of (f, g, node, path), best_g dict,
    goal test on pop, push n only if new_g < best_g[n]. Ties: f, then g, then node name."""
    h = {n: v[2] for n, v in G["nodes"].items()}
    adj = {n: [] for n in G["nodes"]}
    for a, b, c in G["edges"]:
        adj[a].append((b, c))
    s = G["start"]
    pq = [(h[s], 0, s, [s])]
    best = {s: 0}
    steps = []
    while pq and len(steps) < 60:
        f, g, cur, path = heapq.heappop(pq)
        if cur == G["goal"]:
            steps.append(dict(pop=(f, g, cur, path), goal=True, pq=sorted(pq), best=dict(best)))
            return steps, (path, g)
        notes = []
        for n, c in adj[cur]:
            ng = g + c
            if ng < best.get(n, math.inf):
                old = best.get(n)
                best[n] = ng
                heapq.heappush(pq, (ng + h[n], ng, n, path + [n]))
                notes.append(f"push {n} ({fmt(ng)}+{fmt(h[n])}={fmt(ng + h[n])})" + (f", cheaper than best_g = {fmt(old)}" if old is not None else ""))
            else:
                notes.append(f"{n}: {fmt(ng)} ≥ best_g = {fmt(best[n])}, skip")
        steps.append(dict(pop=(f, g, cur, path), notes=notes, pq=sorted(pq), best=dict(best)))
    return steps, None


def pq_table(G, steps):
    h = {n: v[2] for n, v in G["nodes"].items()}
    rows = ["| Step | Pop (lowest f) | Neighbours | pq after: node<sub>path</sub> g+h=f | best_g |", "|---|---|---|---|---|"]
    s0 = G["start"]
    rows.append(f"| 0 | – | – | {s0}<sub>{s0}</sub> 0+{fmt(h[s0])}={fmt(h[s0])} | {s0}:0 |")
    for k, st in enumerate(steps, 1):
        f, g, cur, path = st["pop"]
        pq = " · ".join(f"{n}<sub>{''.join(p)}</sub> {fmt(g2)}+{fmt(h[n])}={fmt(f2)}" for f2, g2, n, p in st["pq"]) or "(empty)"
        best = " ".join(f"{n}:{fmt(v)}" for n, v in st["best"].items())
        act = "🏁 cur = goal: **return path and g**" if st.get("goal") else ("; ".join(st["notes"]) or "no neighbours")
        rows.append(f"| {k} | **{cur}** ({'→'.join(path)}, f={fmt(f)}, g={fmt(g)}) | {act} | {pq} | {best} |")
    return "\n".join(rows)


def lab_search(G):
    """The Lab 3 pseudocode exactly: OPEN/CLOSED sets, pick lowest f (ties alphabetical),
    goal test on selection, skip CLOSED neighbours, update g/f/parent when a cheaper path is found."""
    h = {n: v[2] for n, v in G["nodes"].items()}
    adj = {n: [] for n in G["nodes"]}
    for a, b, c in G["edges"]:
        adj[a].append((b, c))
    s = G["start"]
    O, C = {s}, []
    g, f, parent = {s: 0}, {s: h[s]}, {s: None}
    steps = []
    path = lambda n: (path(parent[n]) if parent[n] else []) + [n]
    while O:
        cur = min(O, key=lambda n: (f[n], n))
        if cur == G["goal"]:
            steps.append(dict(cur=cur, goal=True, O=sorted(O - {cur}, key=lambda n: (f[n], n)), C=list(C), g=dict(g), f=dict(f), parent=dict(parent)))
            return steps, (path(cur), g[cur])
        O.discard(cur)
        C.append(cur)
        notes = []
        for n, c in adj[cur]:
            if n in C:
                notes.append(f"{n} is CLOSED: skip")
                continue
            t = g[cur] + c
            if n not in O or t < g[n]:
                old = (g[n], parent[n]) if n in O else None
                parent[n], g[n], f[n] = cur, t, t + h[n]
                O.add(n)
                notes.append(f"{n}: g = {fmt(g[cur])}+{fmt(c)} = {fmt(t)}, f = {fmt(f[n])}" + (f" (cheaper than {fmt(old[0])} via {old[1]}: **update**)" if old else " (new: add to OPEN)"))
            else:
                notes.append(f"{n}: {fmt(g[cur])}+{fmt(c)} = {fmt(t)} ≥ g({n}) = {fmt(g[n])}: no change")
        steps.append(dict(cur=cur, notes=notes, O=sorted(O, key=lambda n: (f[n], n)), C=list(C), g=dict(g), f=dict(f), parent=dict(parent)))
    return steps, None


def lab_table(G, steps):
    h = {n: v[2] for n, v in G["nodes"].items()}
    rows = ["| Step | current (lowest f in OPEN) | Neighbours examined | OPEN after: node: g + h = f (parent) | CLOSED |", "|---|---|---|---|---|"]
    s0 = G["start"]
    rows.append(f"| 0 | – | – | {s0}: 0+{fmt(h[s0])}={fmt(h[s0])} (–) | ∅ |")
    for k, st in enumerate(steps, 1):
        cur = st["cur"]
        op = " · ".join(f"{n}: {fmt(st['g'][n])}+{fmt(h[n])}={fmt(st['f'][n])} ({st['parent'][n]})" for n in st["O"]) or "∅"
        if st.get("goal"):
            rows.append(f"| {k} | **{cur}** (f={fmt(st['f'][cur])}) | 🏁 current = goal: **stop** and rebuild the path | {op} | {', '.join(st['C'])} |")
        else:
            rows.append(f"| {k} | **{cur}** (f={fmt(st['f'][cur])}) | {'; '.join(st['notes']) or 'no neighbours'} | {op} | {', '.join(st['C'])} |")
    return "\n".join(rows)


def true_costs(G):
    rev = {n: [] for n in G["nodes"]}
    for a, b, c in G["edges"]:
        rev[b].append((a, c))
    dist, q = {G["goal"]: 0}, [(0, G["goal"])]
    while q:
        d, u = heapq.heappop(q)
        if d > dist[u]:
            continue
        for v, c in rev[u]:
            if d + c < dist.get(v, math.inf):
                dist[v] = d + c
                heapq.heappush(q, (d + c, v))
    return dist


def trace_table(G, events, mode="astar"):
    h = {n: v[2] for n, v in G["nodes"].items()}
    lab = {"astar": "g + h = f", "ucs": "g", "greedy": "h"}[mode]
    rows = ["| Step | Pop (expand) | Pushed | Fringe after the step (sorted, " + lab + ") |", "|---|---|---|---|"]

    def item(f, n, g, path):
        if mode == "astar":
            return f"{n}<sub>{''.join(path)}</sub> {fmt(g)}+{fmt(h[n])}={fmt(f)}"
        return f"{n}<sub>{''.join(path)}</sub> {fmt(f)}"

    rows.append(f"| 0 | – | {G['start']} | {item(search_first_f(G, mode), G['start'], 0, [G['start']])} |")
    for k, ev in enumerate(events, 1):
        n, g, f, path = ev["pop"]
        pop = f"**{n}** ({'→'.join(path)}, " + (f"f={fmt(f)}" if mode == "astar" else f"{'g' if mode == 'ucs' else 'h'}={fmt(f)}") + ")"
        if ev.get("goal"):
            pushed = "🏁 goal popped: **stop**"
        elif ev.get("dup"):
            pushed = f"{n} already expanded: skip"
        else:
            pushed = ", ".join(f"{m}({fmt(f2)})" for m, g2, f2 in ev["pushed"]) or "nothing (dead end)"
            if ev["skipped"]:
                pushed += " · not pushed (closed): " + ", ".join(ev["skipped"])
        fr = ", ".join(item(f2, m, g2, p2) for f2, m, _, g2, p2 in ev["fringe"]) or "(empty)"
        rows.append(f"| {k} | {pop} | {pushed} | {fr} |")
    return "\n".join(rows)


def search_first_f(G, mode):
    h0 = G["nodes"][G["start"]][2]
    return h0 if mode in ("astar", "greedy") else 0


def graph_input(G):
    lines = [str(len(G["nodes"]))] + [f"{n} {x} {y} {h}" for n, (x, y, h) in G["nodes"].items()]
    lines += [str(len(G["edges"]))] + [f"{a} {b} {c}" for a, b, c in G["edges"]] + [G["start"], G["goal"]]
    return "\n".join(lines)


def problem(k, G):
    ev, res, expd = search(G)
    evc, resc, expc = search(G, closed=True)
    hstar = true_costs(G)
    h = {n: v[2] for n, v in G["nodes"].items()}
    over = [n for n in h if n in hstar and h[n] > hstar[n]]
    incons = [f"{a}→{b}" for a, b, c in G["edges"] if h[a] > c + h[b]]
    _, opt, _ = search(G, "ucs")
    out = [f":::problem {'basic' if k <= 2 else 'medium' if k <= 5 else 'hard'} | Simulation {k} · {G['name']} | A* simulation", G["note"] + "\n"]
    out.append(f"Directed edges (from → to: cost): " + ", ".join(f"{a}→{b}: {c}" for a, b, c in G["edges"]) + "\n")
    out.append("| node | " + " | ".join(G["nodes"]) + " |\n|---|" + "---|" * len(G["nodes"]) + "\n| h | " + " | ".join(fmt(v[2]) for v in G["nodes"].values()) + " |\n")
    out.append(f"**Question:** Simulate A* from **{G['start']}** to **{G['goal']}**. Show the priority queue after every pop (each entry's g + h = f and its path) and best_g, then the final path and its cost. Ties: smaller f first, then smaller g, then **alphabetical** order. Then say whether h is admissible and consistent, and whether the answer is optimal.\n")
    out.append("Write your own table (Step · Pop · pq · best_g) on paper, then open the answer and compare it row by row. The visualiser below the card replays it (tick *skip worse duplicates* to use best_g).")
    out.append(":::sim")
    psteps, pres = pq_search(G)
    lsteps, lres = lab_search(G)
    out.append("**A\\* exactly as in the exam pseudocode** (priority queue of (f, g, node, path), best_g, goal test on pop). Subscripts show each entry's path.\n")
    out.append(pq_table(G, psteps))
    out.append("")
    if pres:
        out.append(f"**Path: {' → '.join(pres[0])}, cost {fmt(pres[1])}.**\n")
    out.append("**Check the heuristic** (h\\* = the true cheapest cost to the goal):\n")
    out.append("| node | " + " | ".join(G["nodes"]) + " |\n|---|" + "---|" * len(G["nodes"]))
    out.append("| h | " + " | ".join(fmt(h[n]) for n in G["nodes"]) + " |")
    out.append("| h\\* | " + " | ".join(fmt(hstar[n]) if n in hstar else "∞" for n in G["nodes"]) + " |\n")
    out.append(("- ❌ **Not admissible:** h overestimates at " + ", ".join(f"{n} ({fmt(h[n])} > {fmt(hstar[n])})" for n in over) + ".") if over else "- ✅ **Admissible:** h(n) ≤ h\\*(n) for every node.")
    out.append(("- ❌ **Not consistent:** h(n) > cost + h(m) on " + ", ".join(incons) + ".") if incons else "- ✅ **Consistent:** h(n) ≤ c(n, m) + h(m) on every edge.")
    if pres and opt:
        if abs(pres[1] - opt[1]) < 1e-9:
            out.append(f"- ✅ **Optimal:** the cheapest path costs {fmt(opt[1])}, the same as A*'s answer.")
        else:
            out.append(f"- ❌ **Not optimal:** the cheapest path is {' → '.join(opt[0])} with cost {fmt(opt[1])}, but A* returned cost {fmt(pres[1])}, because the heuristic is not admissible.")
    if lres:
        same = pres and lres == pres
        out.append(f"\n<details><summary>The Lab 3 slide version (OPEN / CLOSED sets, parent array) on this graph</summary>\n\n{lab_table(G, lsteps)}\n\nPath: {' → '.join(lres[0])}, cost {fmt(lres[1])}. " + ("Same answer." if same else "⚠️ **Different:** the slide version never re-opens a node in CLOSED, so with an inconsistent heuristic it misses the cheaper path that best_g allows.") + "\n</details>")
    if res:
        same = pres and res[1] == pres[1] and res[0] == pres[0]
        out.append(f"\n<details><summary>The Offline 01 version (no CLOSED set, push every neighbour) on this graph</summary>\n\n{trace_table(G, ev)}\n\nPath: {' → '.join(res[0])}, cost {fmt(res[1])}. " + ("Same answer." if same else "⚠️ **Different.**") + "\n</details>")
    out.append(":::end\n")
    out.append(f":::widget astar-graph\n{graph_input(G)}\n:::\n")
    return "\n".join(out)


def compare_section(G):
    out = ["### A*, UCS and Greedy on the same graph\n", f"Simulation 6's graph, run three ways:\n"]
    for mode, name in (("ucs", "Uniform cost (f = g)"), ("greedy", "Greedy best-first (f = h)"), ("astar", "A* (f = g + h)")):
        ev, res, expd = search(G, mode)
        out.append(f"**{name}:** expanded {', '.join(expd)}{', ' + G['goal'] if res else ''} → path {' → '.join(res[0])}, cost {fmt(res[1])}.\n")
    return "\n".join(out)


HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "astar_head.md")).read()
TAIL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "astar_tail.md")).read()

if __name__ == "__main__":
    body = [HEAD.strip(), "\n## Simulation practice (answers computed by the pseudocode)\n",
            "Each problem gives a directed graph and an h table. **Do it on paper first**, then open **👣 Full simulation**. The graph visualiser under each problem is preloaded with that graph (h values given in the 4th column), so you can replay the search one pop at a time.\n"]
    for k, G in enumerate(GRAPHS, 1):
        body.append(problem(k, G))
    body.append(compare_section(GRAPHS[5]))
    body.append(TAIL.strip())
    open(os.path.join(ROOT, "content", "prep-astar.md"), "w").write("\n".join(body) + "\n")
    for k, G in enumerate(GRAPHS, 1):
        ev, res, expd = search(G)
        evc, resc, _ = search(G, closed=True)
        print(k, G["name"], "path", res, "| closed-set", resc, "| pops", len(ev))
