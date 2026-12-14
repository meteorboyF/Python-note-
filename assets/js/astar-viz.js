// Interactive A* widgets for the AI Search chapter.
//   :::widget astar-graph   (body = graph in the assignment's input format)
//   :::widget astar-grid    (body ignored)
(function () {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const fmt = x => (Number.isInteger(x) ? String(x) : x.toFixed(2));
  const SVGNS = "http://www.w3.org/2000/svg";

  // ------------------------------------------------------------ parsing
  function parseGraph(text) {
    const lines = text.split("\n").map(l => l.trim()).filter(Boolean);
    let i = 0;
    const next = what => { if (i >= lines.length) throw new Error(`Input ended early: expected ${what}`); return lines[i++]; };
    const V = parseInt(next("the number of nodes V"), 10);
    if (!(V > 0)) throw new Error("The first line must be the number of nodes V");
    const coords = {}, adj = {}, order = [], hGiven = {};
    for (let k = 0; k < V; k++) {
      const p = next(`node line ${k + 1} of ${V} (id x y)`).split(/\s+/);
      if (p.length < 3 || isNaN(+p[1]) || isNaN(+p[2])) throw new Error(`Bad node line "${p.join(" ")}": expected "id x y"`);
      coords[p[0]] = [+p[1], +p[2]]; adj[p[0]] = []; order.push(p[0]);
      if (p.length > 3 && !isNaN(+p[3])) hGiven[p[0]] = +p[3];       // optional 4th column: a given h value
    }
    const E = parseInt(next("the number of edges E"), 10);
    if (isNaN(E)) throw new Error("After the nodes comes the number of edges E");
    for (let k = 0; k < E; k++) {
      const p = next(`edge line ${k + 1} of ${E} (from to cost)`).split(/\s+/);
      if (p.length < 3 || isNaN(+p[2])) throw new Error(`Bad edge line "${p.join(" ")}": expected "from to cost"`);
      if (!(p[0] in adj) || !(p[1] in adj)) throw new Error(`Edge ${p[0]} → ${p[1]} uses an unknown node`);
      adj[p[0]].push([p[1], +p[2]]);
    }
    const start = next("the start node"), goal = next("the goal node");
    if (!(start in adj) || !(goal in adj)) throw new Error("Start/goal must be one of the nodes");
    return { coords, adj, order, start, goal, hGiven };
  }

  // --------------------------------------------------------- the search
  // Produces one event per expansion so the UI can replay it step by step.
  function search(G, mode, useBest = true) {
    const [gx, gy] = G.coords[G.goal];
    const euclid = n => (n in G.hGiven ? G.hGiven[n] : Math.hypot(G.coords[n][0] - gx, G.coords[n][1] - gy));
    const h = mode === "ucs" ? () => 0 : euclid;
    const fOf = (g, hv) => (mode === "greedy" ? hv : g + hv);
    let id = 0;
    const states = [];
    const mk = (nid, parent, g) => { const hv = h(nid); const s = { id: id++, nid, parent, g, h: hv, f: fOf(g, hv) }; states.push(s); return s; };
    const less = (a, b) => (a.f !== b.f ? a.f < b.f : a.g !== b.g ? a.g > b.g : a.id < b.id);
    let frontier = [mk(G.start, null, 0)];
    const bestG = { [G.start]: 0 };
    const expanded = [];
    const events = [{ kind: "init", frontier: frontier.slice(), expanded: [], bestG: { ...bestG } }];
    let guard = 0;
    while (frontier.length && guard++ < 400) {
      frontier.sort((a, b) => (less(a, b) ? -1 : 1));
      const cur = frontier.shift();
      const ev = { kind: "pop", cur, pushes: [], skipped: [], frontierBefore: [cur, ...frontier] };
      if (cur.nid === G.goal) {
        ev.goal = true; ev.frontier = frontier.slice(); ev.expanded = expanded.slice(); ev.bestG = { ...bestG };
        events.push(ev);
        return { events, states, result: cur, h };
      }
      if (useBest && cur.g > (bestG[cur.nid] ?? Infinity)) {
        ev.stale = true; ev.frontier = frontier.slice(); ev.expanded = expanded.slice(); ev.bestG = { ...bestG };
        events.push(ev); continue;
      }
      expanded.push(cur.nid);
      for (const [m, c] of G.adj[cur.nid]) {
        const g = cur.g + c;
        if (!useBest || g < (bestG[m] ?? Infinity)) {
          if (g < (bestG[m] ?? Infinity)) bestG[m] = g;
          const s = mk(m, cur, g);
          frontier.push(s); ev.pushes.push(s);
        } else ev.skipped.push({ nid: m, g, old: bestG[m], c });
      }
      ev.frontier = frontier.slice(); ev.expanded = expanded.slice(); ev.bestG = { ...bestG };
      events.push(ev);
    }
    events.push({ kind: "fail", loop: frontier.length > 0, frontier: frontier.slice(), expanded: expanded.slice(), bestG: { ...bestG } });
    return { events, states, result: null, h };
  }
  const pathOf = s => { const p = []; while (s) { p.push(s.nid); s = s.parent; } return p.reverse(); };

  // true cheapest cost from every node to the goal (Dijkstra on reversed edges)
  function trueCostToGoal(G) {
    const rev = {}; G.order.forEach(n => (rev[n] = []));
    for (const n of G.order) for (const [m, c] of G.adj[n]) rev[m].push([n, c]);
    const dist = { [G.goal]: 0 }, done = new Set();
    for (;;) {
      let u = null;
      for (const n in dist) if (!done.has(n) && (u === null || dist[n] < dist[u])) u = n;
      if (u === null) break;
      done.add(u);
      for (const [v, c] of rev[u]) if (dist[u] + c < (dist[v] ?? Infinity)) dist[v] = dist[u] + c;
    }
    return dist;
  }

  // ------------------------------------------------------------- layout
  function layout(G, useCoords, W, H, pad) {
    const pts = {};
    const ids = G.order;
    if (useCoords) {
      const xs = ids.map(n => G.coords[n][0]), ys = ids.map(n => G.coords[n][1]);
      const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
      const sx = (W - 2 * pad) / Math.max(1e-9, x1 - x0 || 1), sy = (H - 2 * pad) / Math.max(1e-9, y1 - y0 || 1);
      ids.forEach(n => (pts[n] = [pad + (x1 === x0 ? (W - 2 * pad) / 2 : (G.coords[n][0] - x0) * sx), H - pad - (y1 === y0 ? (H - 2 * pad) / 2 : (G.coords[n][1] - y0) * sy)]));
      return pts;
    }
    // layered: BFS depth from the start, left to right
    const depth = { [G.start]: 0 }, q = [G.start];
    while (q.length) { const u = q.shift(); for (const [v] of G.adj[u]) if (!(v in depth)) { depth[v] = depth[u] + 1; q.push(v); } }
    let maxD = Math.max(0, ...Object.values(depth));
    ids.forEach(n => { if (!(n in depth)) depth[n] = maxD + 1; });
    if (depth[G.goal] < Math.max(...Object.values(depth))) { /* keep goal where it is */ }
    maxD = Math.max(...ids.map(n => depth[n]));
    const cols = {}; ids.forEach(n => (cols[depth[n]] = cols[depth[n]] || []).push(n));
    for (const d in cols) cols[d].forEach((n, k, arr) => (pts[n] = [pad + (maxD ? (d / maxD) * (W - 2 * pad) : (W - 2 * pad) / 2), pad + ((k + 1) / (arr.length + 1)) * (H - 2 * pad) + (arr.length === 1 ? 0 : 0)]));
    return pts;
  }
  function coordsCollide(G) {
    const seen = new Set();
    for (const n of G.order) { const k = G.coords[n].join(","); if (seen.has(k)) return true; seen.add(k); }
    const ys = new Set(G.order.map(n => G.coords[n][1])), xs = new Set(G.order.map(n => G.coords[n][0]));
    return G.order.length > 2 && (ys.size === 1 || xs.size === 1);
  }

  // =============================================================== GRAPH
  const SAMPLES = {
    "Sample 1 (assignment)": "6\nS 6 0\nA 6 0\nB 1 0\nC 2 0\nD 1 0\nG 0 0\n9\nS A 1\nS C 2\nS D 4\nA B 2\nB A 2\nB G 1\nC S 2\nC G 4\nD G 4\nS\nG",
    "Sample 2 (assignment)": "3\nS 1 2\nA 2 2\nG 4 5\n3\nS A 1\nA G 1\nS G 10\nS\nG",
    "Admissible map": "7\nS 0 0\nA 2 2\nB 3 0\nC 5 3\nD 6 0\nE 8 2\nG 10 0\n10\nS A 3\nS B 3\nA C 3\nB C 4\nB D 3\nC E 3\nD E 4\nD G 6\nE G 3\nC G 7\nS\nG",
    "Greedy trap": "5\nS 0 0\nA 4 1\nB 1 3\nC 3 4\nG 5 0\n5\nS A 7\nA G 6\nS B 2\nB C 2\nC G 5\nS\nG",
    "No path": "4\nS 0 0\nA 1 0\nB 2 0\nG 3 0\n3\nS A 1\nA S 1\nB G 1\nS\nG",
  };

  function mountGraph(host, initial) {
    host.classList.add("asv");
    host.innerHTML = `
      <div class="asv-top">
        <div class="asv-in">
          <label>Graph input <span class="muted">(V, "id x y [h]" lines, E, "from to cost" lines, start, goal. The optional 4th number on a node line is a given h; without it h = straight-line distance)</span></label>
          <textarea spellcheck="false" rows="9"></textarea>
          <div class="asv-chips">${Object.keys(SAMPLES).map(k => `<button class="chip" data-sample="${esc(k)}">${esc(k)}</button>`).join("")}</div>
        </div>
        <div class="asv-opts">
          <label>Algorithm
            <select data-o="mode"><option value="astar">A*  f = g + h</option><option value="ucs">Uniform cost  f = g (h = 0)</option><option value="greedy">Greedy best-first  f = h</option></select></label>
          <label>Drawing
            <select data-o="lay"><option value="auto">auto (best looking)</option><option value="coords">use x, y coordinates</option><option value="layers">layers from the start</option></select></label>
          <label class="chk"><input type="checkbox" data-o="best"> skip worse duplicates (best_g); off = exactly the assignment's pseudocode</label>
          <label class="chk"><input type="checkbox" data-o="quiz"> 🎯 Predict the next pop</label>
          <div class="asv-btns"><button class="primary" data-a="run">▶ Run</button><button data-a="back">◀</button><button data-a="step">Step ▶</button><button data-a="reset">⟲ Reset</button></div>
          <label>Speed <input type="range" min="150" max="1600" value="800" data-o="speed"></label>
          <div class="asv-count muted"></div>
        </div>
      </div>
      <div class="asv-err" hidden></div>
      <div class="asv-main">
        <div class="asv-left"><svg class="asv-svg" viewBox="0 0 560 380" role="img" aria-label="graph"></svg>
          <div class="asv-legend"><span><i class="lg cur"></i>being expanded</span><span><i class="lg open"></i>in the queue</span><span><i class="lg done"></i>expanded</span><span><i class="lg path"></i>final path</span><span class="muted">number under a node = h</span></div></div>
        <div class="asv-right"><div class="asv-narr"></div><div class="asv-q"></div></div>
      </div>
      <details class="asv-check"><summary>🔬 Check the heuristic: admissible? consistent? truly optimal?</summary><div class="asv-checkbody"></div></details>`;
    const ta = host.querySelector("textarea");
    ta.value = (initial || SAMPLES["Sample 2 (assignment)"]).trim();
    const opt = k => host.querySelector(`[data-o="${k}"]`);
    let G = null, run = null, i = 0, timer = null, waiting = null;

    const stop = () => { clearInterval(timer); timer = null; host.querySelector('[data-a="run"]').textContent = "▶ Run"; };
    function build() {
      stop();
      const err = host.querySelector(".asv-err");
      try { G = parseGraph(ta.value); err.hidden = true; }
      catch (e) { err.hidden = false; err.textContent = "⚠️ " + e.message; G = null; run = null; host.querySelector(".asv-svg").innerHTML = ""; host.querySelector(".asv-narr").innerHTML = ""; host.querySelector(".asv-q").innerHTML = ""; return; }
      run = search(G, opt("mode").value, opt("best").checked); i = 0; waiting = null;
      renderCheck(); draw();
    }
    function renderCheck() {
      const hstar = trueCostToGoal(G);
      const [gx, gy] = G.coords[G.goal];
      const h = n => (opt("mode").value === "ucs" ? 0 : n in G.hGiven ? G.hGiven[n] : Math.hypot(G.coords[n][0] - gx, G.coords[n][1] - gy));
      const rows = G.order.map(n => {
        const ok = !(n in hstar) || h(n) <= hstar[n] + 1e-9;
        return `<tr class="${ok ? "" : "bad"}"><td>${esc(n)}</td><td>${fmt(h(n))}</td><td>${n in hstar ? fmt(hstar[n]) : "∞ (can't reach G)"}</td><td>${ok ? "✅" : "❌ overestimates"}</td></tr>`;
      }).join("");
      const badEdges = [];
      for (const n of G.order) for (const [m, c] of G.adj[n]) if (h(n) > c + h(m) + 1e-9) badEdges.push(`${n}→${m}: h(${n}) = ${fmt(h(n))} > ${fmt(c)} + h(${m}) = ${fmt(c + h(m))}`);
      const opt0 = search(G, "ucs").result;
      const res = run.result;
      const verdict = !opt0 ? "There is no path from the start to the goal." :
        !res ? "This algorithm found no path." :
        Math.abs(res.g - opt0.g) < 1e-9 ? `✅ ${opt("mode").value === "astar" ? "A*" : "This run"} found an optimal path (cost ${fmt(res.g)}).` :
        `❌ This run returned cost <b>${fmt(res.g)}</b> (${pathOf(res).join(" → ")}), but the true optimum is <b>${fmt(opt0.g)}</b> (${pathOf(opt0).join(" → ")}).`;
      host.querySelector(".asv-checkbody").innerHTML = `
        <p><b>Admissible</b> means h(n) ≤ h*(n), the TRUE cheapest cost from n to the goal (computed here with Dijkstra on the reversed edges).</p>
        <table class="asv-tab"><tr><th>node</th><th>h(n)</th><th>h*(n) true cost</th><th>admissible?</th></tr>${rows}</table>
        <p><b>Consistent</b> means h(n) ≤ cost(n→m) + h(m) for every edge. ${badEdges.length ? `❌ Violated on: ${badEdges.map(esc).join("; ")}` : "✅ It holds on every edge."}</p>
        <p class="asv-verdict">${verdict}</p>`;
    }
    function svgEl(tag, attrs, text) { const e = document.createElementNS(SVGNS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }
    function draw() {
      if (!run) return;
      const ev = run.events[i], last = i === run.events.length - 1;
      host.querySelector(".asv-count").textContent = `Step ${i} / ${run.events.length - 1}`;
      // ----- graph
      const svg = host.querySelector(".asv-svg"); svg.innerHTML = "";
      const W = 560, H = 380, R = 18;
      const lay = opt("lay").value;
      const useCoords = lay === "coords" || (lay === "auto" && !coordsCollide(G));
      const P = layout(G, useCoords, W, H, 44);
      const defs = svgEl("defs", {});
      ["e", "p"].forEach(k => { const m = svgEl("marker", { id: `ah-${k}-${host.dataset.uid}`, viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" }); m.appendChild(svgEl("path", { d: "M0,0 L10,5 L0,10 z", class: k === "p" ? "ah-path" : "ah" })); defs.appendChild(m); });
      svg.appendChild(defs);
      const finalPath = ev.goal ? pathOf(ev.cur) : [];
      const onPath = (a, b) => { for (let k = 0; k + 1 < finalPath.length; k++) if (finalPath[k] === a && finalPath[k + 1] === b) return true; return false; };
      const curPath = ev.cur ? pathOf(ev.cur) : [];
      const onCur = (a, b) => { for (let k = 0; k + 1 < curPath.length; k++) if (curPath[k] === a && curPath[k + 1] === b) return true; return false; };
      for (const a of G.order) for (const [b, c] of G.adj[a]) {
        const [x1, y1] = P[a], [x2, y2] = P[b];
        const both = G.adj[b].some(([t]) => t === a);
        const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1;
        const nx = -dy / L, ny = dx / L, bend = both ? 18 : (L < 1 ? 0 : 0);
        const mx = (x1 + x2) / 2 + nx * bend, my = (y1 + y2) / 2 + ny * bend;
        const sx = x1 + (dx / L) * R, sy = y1 + (dy / L) * R, ex = x2 - (dx / L) * (R + 2), ey = y2 - (dy / L) * (R + 2);
        const cls = onPath(a, b) ? "edge path" : onCur(a, b) ? "edge cur" : "edge";
        svg.appendChild(svgEl("path", { d: `M${sx},${sy} Q${mx},${my} ${ex},${ey}`, class: cls, "marker-end": `url(#ah-${onPath(a, b) ? "p" : "e"}-${host.dataset.uid})` }));
        const lx = (x1 + 2 * mx + x2) / 4 + nx * 8, ly = (y1 + 2 * my + y2) / 4 + ny * 8;
        svg.appendChild(svgEl("text", { x: lx, y: ly + 4, class: "elab" }, fmt(c)));
      }
      const inQ = new Set((ev.frontier || []).map(s => s.nid));
      const done = new Set(ev.expanded || []);
      for (const n of G.order) {
        const [x, y] = P[n];
        let cls = "node";
        if (finalPath.includes(n)) cls += " path"; else if (ev.cur && ev.cur.nid === n) cls += " cur"; else if (done.has(n)) cls += " done"; else if (inQ.has(n)) cls += " open";
        if (n === G.start) cls += " start"; if (n === G.goal) cls += " goal";
        const g = svgEl("g", { class: cls });
        g.appendChild(svgEl("circle", { cx: x, cy: y, r: R }));
        g.appendChild(svgEl("text", { x, y: y + 5, class: "nlab" }, n));
        g.appendChild(svgEl("text", { x, y: y + R + 13, class: "hlab" }, "h=" + fmt(run.h(n))));
        svg.appendChild(g);
      }
      // ----- narration
      const mode = opt("mode").value;
      const fName = mode === "greedy" ? "f = h" : mode === "ucs" ? "f = g" : "f = g + h";
      let t = "";
      if (ev.kind === "init") t = `<p><b>Start.</b> Put the start state <code>${esc(G.start)}</code> in the priority queue with g = 0, h = ${fmt(run.h(G.start))}, so ${fName} = ${fmt(run.events[0].frontier[0].f)}.</p><p class="muted">Press <b>Step ▶</b>: each step takes out (pops) the state with the <b>smallest f</b> and expands it.</p>`;
      else if (ev.kind === "fail") t = ev.loop
        ? `<p class="bad"><b>Stopped after 400 expansions.</b> The goal is unreachable, and without the best_g check the search keeps going round the cycle forever, pushing ever more expensive copies. Tick "skip worse duplicates" to see it terminate.</p>`
        : `<p class="bad"><b>The queue is empty and the goal was never popped:</b> there is no path from ${esc(G.start)} to ${esc(G.goal)}.</p>`;
      else {
        const c = ev.cur;
        t += `<p><b>Pop ${esc(c.nid)}</b> via <code>${pathOf(c).join(" → ")}</code>: it has the smallest f in the queue (g = ${fmt(c.g)}, h = ${fmt(c.h)}, f = ${fmt(c.f)}).</p>`;
        if (ev.goal) t += `<p class="good">🏁 <b>${esc(c.nid)} is the goal → stop.</b> Backtrack through the parents: <b>${pathOf(c).join(" → ")}</b>, cost <b>${fmt(c.g)}</b>.</p>`;
        else if (ev.stale) t += `<p>⏭️ ${esc(c.nid)} was already reached more cheaply (best g = ${fmt(ev.bestG[c.nid])}), so this copy is <b>outdated</b>: skip it.</p>`;
        else {
          t += `<p>Not the goal, so <b>expand</b> it: look at every edge leaving ${esc(c.nid)}.</p><ul>`;
          if (!ev.pushes.length && !ev.skipped.length) t += `<li>${esc(c.nid)} has no outgoing edges: a dead end.</li>`;
          ev.pushes.forEach(s => (t += `<li>➕ push <b>${esc(s.nid)}</b>: g = ${fmt(c.g)} + ${fmt(s.g - c.g)} = ${fmt(s.g)}, h = ${fmt(s.h)}, <b>f = ${fmt(s.f)}</b></li>`));
          ev.skipped.forEach(s => (t += `<li class="muted">✖ ${esc(c.nid)}→${esc(s.nid)}: g would be ${fmt(s.g)}, but ${esc(s.nid)} is already reachable with g = ${fmt(s.old)}, so skip it</li>`));
          t += `</ul>`;
        }
      }
      if (last && run.result && ev.goal) {
        const best = search(G, "ucs").result;
        if (best && best.g < run.result.g - 1e-9) t += `<p class="bad">⚠️ Not optimal! <b>${pathOf(best).join(" → ")}</b> costs only ${fmt(best.g)}. Open "Check the heuristic" below to see which h overestimates.</p>`;
      }
      host.querySelector(".asv-narr").innerHTML = t;
      // ----- queue table
      const fr = (ev.frontier || []).slice().sort((a, b) => (a.f !== b.f ? a.f - b.f : b.g - a.g || a.id - b.id));
      host.querySelector(".asv-q").innerHTML = `<h5>Priority queue after this step <span class="muted">(sorted: the top row is popped next)</span></h5>
        ${fr.length ? `<table class="asv-tab"><tr><th>node</th><th>path</th><th>g</th><th>h</th><th>f</th></tr>${fr.map((s, k) => `<tr class="${k === 0 ? "next" : ""}" data-nid="${esc(s.nid)}" data-sid="${s.id}"><td><b>${esc(s.nid)}</b></td><td>${pathOf(s).join("→")}</td><td>${fmt(s.g)}</td><td>${fmt(s.h)}</td><td><b>${fmt(s.f)}</b></td></tr>`).join("")}</table>` : `<p class="muted">(empty)</p>`}
        <p class="muted">Expanded so far: ${(ev.expanded || []).join(", ") || "none"}</p>`;
    }
    function step(d) {
      if (!run) return;
      if (d > 0 && opt("quiz").checked && i < run.events.length - 1 && run.events[i + 1].kind === "pop") return ask();
      i = Math.max(0, Math.min(run.events.length - 1, i + d)); draw();
      if (i === run.events.length - 1) stop();
    }
    function ask() {
      stop();
      const nextPop = run.events[i + 1].cur;
      const box = host.querySelector(".asv-narr");
      box.innerHTML = `<p class="quizp">🎯 <b>Which state is popped next?</b> Click its row in the queue table.</p>`;
      host.querySelectorAll(".asv-q tr[data-sid]").forEach(tr => {
        tr.classList.remove("next"); tr.classList.add("pick");
        tr.onclick = () => {
          const ok = +tr.dataset.sid === nextPop.id;
          host.querySelectorAll(".asv-q tr").forEach(r => (r.onclick = null));
          i++; draw();
          host.querySelector(".asv-narr").insertAdjacentHTML("afterbegin", `<p class="${ok ? "good" : "bad"}">${ok ? "✅ Correct!" : `❌ Not quite: <b>${esc(nextPop.nid)}</b> has the smallest f = ${fmt(nextPop.f)}${nextPop.f === +tr.querySelector("td:last-child").textContent ? " (tie: the larger g wins)" : ""}.`}</p>`);
        };
      });
    }
    host.querySelector('[data-a="step"]').onclick = () => step(1);
    host.querySelector('[data-a="back"]').onclick = () => step(-1);
    host.querySelector('[data-a="reset"]').onclick = () => { stop(); i = 0; draw(); };
    host.querySelector('[data-a="run"]').onclick = () => {
      if (timer) return stop();
      if (!run) build(); if (!run) return;
      if (i >= run.events.length - 1) i = 0;
      host.querySelector('[data-a="run"]').textContent = "⏸ Pause";
      timer = setInterval(() => step(1), +opt("speed").value);
    };
    opt("mode").onchange = build; opt("best").onchange = build; opt("lay").onchange = () => draw();
    ta.addEventListener("input", () => { clearTimeout(ta._t); ta._t = setTimeout(build, 400); });
    host.querySelectorAll("[data-sample]").forEach(b => (b.onclick = () => { ta.value = SAMPLES[b.dataset.sample]; build(); }));
    build();
  }

  // ================================================================ GRID
  function mountGrid(host) {
    host.classList.add("asg");
    const R = 13, C = 26;
    let start = [6, 3], goal = [6, 22];
    const wall = new Set(["2,12", "3,12", "4,12", "5,12", "6,12", "7,12", "8,12", "9,12", "3,17", "4,17", "5,17", "6,17", "7,17", "8,17", "9,17", "10,17", "11,17"]);
    host.innerHTML = `
      <div class="asg-bar">
        <label>Algorithm <select data-o="mode"><option value="astar">A*</option><option value="ucs">Uniform cost (Dijkstra)</option><option value="greedy">Greedy best-first</option></select></label>
        <label>Heuristic <select data-o="h"><option value="man">Manhattan |dx|+|dy|</option><option value="euc">Euclidean</option><option value="zero">zero (h = 0)</option><option value="x3">Manhattan × 3 (inadmissible!)</option></select></label>
        <label class="chk"><input type="checkbox" data-o="diag"> diagonal moves (cost 1.41)</label>
        <label>Tool <select data-o="tool"><option value="wall">draw / erase walls</option><option value="start">move start</option><option value="goal">move goal</option></select></label>
      </div>
      <div class="asg-bar">
        <button class="primary" data-a="run">▶ Run</button><button data-a="step">Step ▶</button><button data-a="instant">⚡ Instant</button><button data-a="clear">Clear search</button><button data-a="walls">Clear walls</button><button data-a="maze">🎲 Random walls</button><button data-a="compare">📊 Compare all</button>
        <label>Speed <input type="range" min="5" max="200" value="40" data-o="speed"></label>
      </div>
      <div class="asg-grid" style="grid-template-columns:repeat(${C},1fr)"></div>
      <div class="asg-info"><span class="asg-stats"></span><span class="asg-hover muted">Hover a cell to see its g, h and f.</span></div>
      <div class="asg-legend"><span><i class="lg open"></i>frontier (in the queue)</span><span><i class="lg done"></i>expanded</span><span><i class="lg path"></i>path</span><span><i class="lg wall"></i>wall</span></div>
      <div class="asg-compare"></div>`;
    const gridEl = host.querySelector(".asg-grid");
    const opt = k => host.querySelector(`[data-o="${k}"]`);
    const cells = [];
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) { const d = document.createElement("div"); d.className = "cell"; d.dataset.r = r; d.dataset.c = c; gridEl.appendChild(d); cells.push(d); }
    const cellAt = (r, c) => cells[r * C + c];
    let gen = null, timer = null, info = {}, painting = null;
    const key = (r, c) => r + "," + c;

    function hFun(kind, r, c) {
      const dr = Math.abs(r - goal[0]), dc = Math.abs(c - goal[1]);
      if (kind === "zero") return 0;
      if (kind === "euc") return Math.hypot(dr, dc);
      if (kind === "x3") return 3 * (dr + dc);
      return opt("diag").checked ? Math.max(dr, dc) + (Math.SQRT2 - 1) * Math.min(dr, dc) : dr + dc;   // octile when diagonal
    }
    function* searchGen(mode, hk, diag) {
      const h = (r, c) => (mode === "ucs" ? 0 : hFun(hk, r, c));
      const open = [], gBest = new Map(), parent = new Map(), closed = new Set();
      let n = 0;
      const push = (r, c, g, p) => { const hv = h(r, c); open.push({ r, c, g, h: hv, f: mode === "greedy" ? hv : g + hv, n: n++ }); gBest.set(key(r, c), g); parent.set(key(r, c), p); };
      push(start[0], start[1], 0, null);
      const moves = [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1]].concat(diag ? [[1, 1, Math.SQRT2], [1, -1, Math.SQRT2], [-1, 1, Math.SQRT2], [-1, -1, Math.SQRT2]] : []);
      while (open.length) {
        let bi = 0;
        for (let k = 1; k < open.length; k++) { const a = open[k], b = open[bi]; if (a.f < b.f - 1e-9 || (Math.abs(a.f - b.f) < 1e-9 && (a.h < b.h - 1e-9 || (Math.abs(a.h - b.h) < 1e-9 && a.n < b.n)))) bi = k; }
        const cur = open.splice(bi, 1)[0]; const k0 = key(cur.r, cur.c);
        if (closed.has(k0) || cur.g > gBest.get(k0) + 1e-9) continue;
        closed.add(k0);
        if (cur.r === goal[0] && cur.c === goal[1]) {
          const path = []; let k = k0; while (k) { path.push(k); k = parent.get(k); }
          yield { cur, open, closed, gBest, path: path.reverse(), cost: cur.g, done: true, h }; return;
        }
        for (const [dr, dc, w] of moves) {
          const r = cur.r + dr, c = cur.c + dc;
          if (r < 0 || c < 0 || r >= R || c >= C || wall.has(key(r, c))) continue;
          if (dr && dc && (wall.has(key(cur.r + dr, cur.c)) || wall.has(key(cur.r, cur.c + dc)))) continue;   // no corner cutting
          const g = cur.g + w;
          if (g < (gBest.get(key(r, c)) ?? Infinity) - 1e-9) push(r, c, g, k0);
        }
        yield { cur, open, closed, gBest, h };
      }
      yield { done: true, fail: true, closed, open: [], gBest, h };
    }
    function paint(st) {
      cells.forEach(d => { d.className = "cell"; d.textContent = ""; });
      wall.forEach(k => { const [r, c] = k.split(",").map(Number); cellAt(r, c).classList.add("wall"); });
      if (st) {
        st.closed.forEach(k => { const [r, c] = k.split(",").map(Number); cellAt(r, c).classList.add("done"); });
        st.open.forEach(o => cellAt(o.r, o.c).classList.add("open"));
        if (st.cur) cellAt(st.cur.r, st.cur.c).classList.add("cur");
        (st.path || []).forEach(k => { const [r, c] = k.split(",").map(Number); cellAt(r, c).classList.add("path"); });
        info = { gBest: st.gBest, h: st.h };
        const stats = host.querySelector(".asg-stats");
        stats.innerHTML = st.done ? (st.fail ? `<b class="bad">No path.</b> Expanded ${st.closed.size} cells.` : `<b>Path cost ${fmt(+st.cost.toFixed(2))}</b> · expanded <b>${st.closed.size}</b> cells · ${st.path.length} cells on the path`) : `Expanded ${st.closed.size} cells · ${st.open.length} in the queue`;
      }
      cellAt(start[0], start[1]).classList.add("s"); cellAt(start[0], start[1]).textContent = "S";
      cellAt(goal[0], goal[1]).classList.add("g"); cellAt(goal[0], goal[1]).textContent = "G";
    }
    const stop = () => { clearInterval(timer); timer = null; host.querySelector('[data-a="run"]').textContent = "▶ Run"; };
    const fresh = () => { stop(); gen = searchGen(opt("mode").value, opt("h").value, opt("diag").checked); };
    function tick() { if (!gen) fresh(); const n = gen.next(); if (n.done) { stop(); return; } paint(n.value); if (n.value.done) { stop(); gen = null; } }
    host.querySelector('[data-a="step"]').onclick = () => { stop(); tick(); };
    host.querySelector('[data-a="run"]').onclick = () => { if (timer) return stop(); if (!gen) fresh(); host.querySelector('[data-a="run"]').textContent = "⏸ Pause"; timer = setInterval(tick, 205 - +opt("speed").value); };
    host.querySelector('[data-a="instant"]').onclick = () => { fresh(); let last, n; while (!(n = gen.next()).done) { last = n.value; if (last.done) break; } paint(last); gen = null; };
    host.querySelector('[data-a="clear"]').onclick = () => { fresh(); gen = null; paint(null); host.querySelector(".asg-stats").textContent = ""; };
    host.querySelector('[data-a="walls"]').onclick = () => { wall.clear(); host.querySelector('[data-a="clear"]').onclick(); };
    host.querySelector('[data-a="maze"]').onclick = () => { wall.clear(); for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) if (Math.random() < 0.28 && !(r === start[0] && c === start[1]) && !(r === goal[0] && c === goal[1])) wall.add(key(r, c)); host.querySelector('[data-a="clear"]').onclick(); };
    host.querySelector('[data-a="compare"]').onclick = () => {
      const rows = [["A* (Manhattan/octile)", "astar", "man"], ["A* (Euclidean)", "astar", "euc"], ["Uniform cost (h = 0)", "ucs", "zero"], ["Greedy best-first", "greedy", "man"], ["A* with h × 3 (inadmissible)", "astar", "x3"]].map(([name, m, hk]) => {
        const g = searchGen(m, hk, opt("diag").checked); let last, n; while (!(n = g.next()).done) { last = n.value; if (last.done) break; }
        return { name, cost: last.fail ? null : last.cost, exp: last.closed.size };
      });
      const best = Math.min(...rows.filter(r => r.cost != null).map(r => r.cost));
      host.querySelector(".asg-compare").innerHTML = `<table class="asv-tab"><tr><th>algorithm</th><th>path cost</th><th>cells expanded</th><th>optimal?</th></tr>${rows.map(r => `<tr><td>${r.name}</td><td>${r.cost == null ? "no path" : fmt(+r.cost.toFixed(2))}</td><td>${r.exp}</td><td>${r.cost == null ? "–" : Math.abs(r.cost - best) < 1e-6 ? "✅" : "❌"}</td></tr>`).join("")}</table>
        <p class="muted">Same map, same start and goal. A good admissible heuristic keeps the cost optimal while expanding far fewer cells than uniform cost. Greedy and the inflated heuristic expand even fewer cells, but can return longer paths.</p>`;
    };
    ["mode", "h", "diag"].forEach(k => (opt(k).onchange = () => { host.querySelector('[data-a="clear"]').onclick(); }));
    const apply = d => {
      const r = +d.dataset.r, c = +d.dataset.c, k = key(r, c), tool = opt("tool").value;
      if (tool === "start") { if (!wall.has(k)) start = [r, c]; }
      else if (tool === "goal") { if (!wall.has(k)) goal = [r, c]; }
      else if (!(r === start[0] && c === start[1]) && !(r === goal[0] && c === goal[1])) { if (painting === null) painting = !wall.has(k); painting ? wall.add(k) : wall.delete(k); }
      fresh(); gen = null; paint(null);
    };
    gridEl.addEventListener("pointerdown", e => { const d = e.target.closest(".cell"); if (!d) return; e.preventDefault(); painting = null; apply(d); gridEl._down = true; });
    gridEl.addEventListener("pointerover", e => {
      const d = e.target.closest(".cell"); if (!d) return;
      if (gridEl._down && opt("tool").value === "wall") apply(d);
      const r = +d.dataset.r, c = +d.dataset.c, g = info.gBest && info.gBest.get(key(r, c));
      host.querySelector(".asg-hover").textContent = g == null ? `cell (${r}, ${c}): not reached yet` : `cell (${r}, ${c}): g = ${fmt(+g.toFixed(2))}, h = ${fmt(+info.h(r, c).toFixed(2))}, f = ${fmt(+(g + info.h(r, c)).toFixed(2))}`;
    });
    window.addEventListener("pointerup", () => { gridEl._down = false; painting = null; });
    paint(null);
  }

  let uid = 0;
  window.Widgets = Object.assign(window.Widgets || {}, {
    "astar-graph": (el, body) => { el.dataset.uid = ++uid; mountGraph(el, body); },
    "astar-grid": el => { el.dataset.uid = ++uid; mountGrid(el); },
  });
  window.AStarCore = { parseGraph, search, pathOf, trueCostToGoal };
})();
