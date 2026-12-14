// Interactive CSP (map colouring) simulator for the Lab Mid Prep CSP tab.
//   :::widget csp-map
//   vars: WA NT Q NSW V SA T        (also the "given" variable order)
//   domain: R G B                   (also the "given" value order)
//   edges: WA-NT WA-SA ...          (constraint: neighbours differ)
//   pos: WA 0 3  NT 2 5 ...         (optional drawing positions)
//   :::
// The search mirrors tools/prep/build_csp.py exactly, so the widget and the
// worked answers always agree.
(function () {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const PALETTE = { R: "#E15759", G: "#59A14F", B: "#4E79A7", Y: "#EDC948", O: "#F28E2B", P: "#B07AA1" };
  const EXTRA = ["#E15759", "#59A14F", "#4E79A7", "#EDC948", "#B07AA1", "#76B7B2"];
  const clone = d => Object.fromEntries(Object.entries(d).map(([k, v]) => [k, v.slice()]));

  function parse(text) {
    const get = k => { const m = text.match(new RegExp("^\\s*" + k + ":\\s*(.*)$", "mi")); return m ? m[1].trim() : ""; };
    const vars = get("vars").split(/\s+/).filter(Boolean);
    const dom = get("domain").split(/\s+/).filter(Boolean);
    if (!vars.length) throw new Error('Write the variables on a line starting "vars:"');
    if (!dom.length) throw new Error('Write the values on a line starting "domain:"');
    const nb = Object.fromEntries(vars.map(v => [v, []])), edges = [];
    for (const e of get("edges").split(/\s+/).filter(Boolean)) {
      const [a, b] = e.split("-");
      if (!(a in nb) || !(b in nb)) throw new Error(`Edge "${e}" uses an unknown variable`);
      nb[a].push(b); nb[b].push(a); edges.push([a, b]);
    }
    const pos = {}, pt = get("pos").split(/\s+/).filter(Boolean);
    for (let i = 0; i + 2 < pt.length + 1; i += 3) if (pt[i] in nb) pos[pt[i]] = [+pt[i + 1], +pt[i + 2]];
    vars.forEach((v, i) => { if (!pos[v]) { const a = (2 * Math.PI * i) / vars.length; pos[v] = [Math.cos(a) * 3, Math.sin(a) * 3]; } });
    return { vars, dom, nb, edges, pos };
  }

  // ---------------------------------------------------------------- solver
  function solve(P, varOrder, valOrder, inference) {
    const ev = [], limit = 400;
    const deg = (v, A) => P.nb[v].filter(n => !(n in A)).length;
    function select(A, D) {
      const un = P.vars.filter(v => !(v in A));
      if (varOrder === "static") return [un[0], "it's next in the given order"];
      const key = v => [D[v].length, varOrder === "mrv-degree" ? -deg(v, A) : 0, P.vars.indexOf(v)];
      const best = un.slice().sort((a, b) => { const x = key(a), y = key(b); return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; })[0];
      const tied = un.filter(v => D[v].length === D[best].length);
      let why = `MRV: it has the fewest legal values left (${D[best].length})`;
      if (tied.length > 1) why += `; tied with ${tied.filter(t => t !== best).join(", ")}, ` + (varOrder === "mrv-degree" ? `broken by degree (${best} constrains ${deg(best, A)} unassigned variables)` : "broken by the given order");
      return [best, why];
    }
    function values(v, A, D) {
      if (valOrder === "static") return [D[v].slice(), ""];
      const un = P.nb[v].filter(n => !(n in A));
      const cost = Object.fromEntries(D[v].map(x => [x, un.reduce((s, n) => s + D[n].filter(y => y === x).length, 0)]));
      const order = D[v].slice().sort((a, b) => cost[a] - cost[b] || D[v].indexOf(a) - D[v].indexOf(b));
      return [order, "LCV order: " + order.map(x => `${x} (rules out ${cost[x]})`).join(", ")];
    }
    function ac3(D, A, queue) {
      while (queue.length) {
        const [xi, xj] = queue.shift();
        const removed = D[xi].filter(x => !D[xj].some(y => y !== x));
        if (removed.length) {
          D[xi] = D[xi].filter(x => !removed.includes(x));
          if (!D[xi].length) return xi;
          for (const xk of P.nb[xi]) if (xk !== xj && !(xk in A)) queue.push([xk, xi]);
        }
      }
      return null;
    }
    function bt(A, D) {
      if (ev.length > limit) return null;
      if (Object.keys(A).length === P.vars.length) { ev.push({ t: "solution", A: { ...A }, D }); return { ...A }; }
      const [v, why] = select(A, D);
      const [order, lcv] = values(v, A, D);
      ev.push({ t: "select", v, why, lcv, A: { ...A }, D });
      for (const x of order) {
        const bad = P.nb[v].filter(n => n in A && A[n] === x);
        if (bad.length) { ev.push({ t: "conflict", v, x, bad, A: { ...A }, D }); continue; }
        A[v] = x;
        const nd = clone(D); nd[v] = [x];
        let pruned = {}, fail = null;
        if (inference === "fc") {
          for (const n of P.nb[v]) {
            if (n in A) continue;
            const keep = nd[n].filter(y => y !== x);
            if (keep.length < nd[n].length) pruned[n] = nd[n].filter(y => y === x);
            nd[n] = keep;
            if (!keep.length && !fail) fail = n;
          }
        } else if (inference === "mac") {
          const before = clone(nd);
          fail = ac3(nd, A, P.nb[v].filter(n => !(n in A)).map(n => [n, v]));
          for (const n of P.vars) if (!(n in A) && nd[n].length < before[n].length) pruned[n] = before[n].filter(y => !nd[n].includes(y));
        }
        ev.push({ t: "assign", v, x, pruned, fail, A: { ...A }, D: nd });
        if (!fail) { const r = bt(A, nd); if (r) return r; }
        delete A[v];
        ev.push({ t: "undo", v, x, A: { ...A }, D });
      }
      ev.push({ t: "backtrack", v, A: { ...A }, D });
      return null;
    }
    const res = bt({}, Object.fromEntries(P.vars.map(v => [v, P.dom.slice()])));
    if (!res && ev.length <= limit) ev.push({ t: "nosolution", A: {}, D: Object.fromEntries(P.vars.map(v => [v, []])) });
    return ev;
  }

  // ---------------------------------------------------------------- widget
  function mount(host, body) {
    host.classList.add("cspv");
    host.innerHTML = `
      <div class="cspv-top">
        <div class="cspv-in"><label>Problem <span class="muted">(vars / domain / edges as "A-B" / optional pos)</span></label>
          <textarea spellcheck="false" rows="5"></textarea></div>
        <div class="cspv-opts">
          <label>Choose variable <select data-o="var"><option value="static">given order</option><option value="mrv">MRV</option><option value="mrv-degree">MRV + degree tie-break</option></select></label>
          <label>Order values <select data-o="val"><option value="static">given order</option><option value="lcv">LCV</option></select></label>
          <label>Inference <select data-o="inf"><option value="none">none (plain backtracking)</option><option value="fc">forward checking</option><option value="mac">AC-3 after each assignment (MAC)</option></select></label>
          <div class="asv-btns"><button class="primary" data-a="run">▶ Run</button><button data-a="back">◀</button><button data-a="step">Step ▶</button><button data-a="reset">⟲ Reset</button></div>
          <label>Speed <input type="range" min="150" max="1600" value="700" data-o="speed"></label>
          <div class="cspv-count muted"></div>
        </div>
      </div>
      <div class="asv-err" hidden></div>
      <div class="cspv-main">
        <div class="cspv-left"><svg class="cspv-svg" viewBox="0 0 520 360" role="img" aria-label="constraint graph"></svg></div>
        <div class="cspv-right"><div class="asv-narr cspv-narr"></div><div class="cspv-doms"></div></div>
      </div>`;
    const ta = host.querySelector("textarea"); ta.value = body.trim();
    const opt = k => host.querySelector(`[data-o="${k}"]`);
    let P = null, ev = [], i = 0, timer = null;
    const stop = () => { clearInterval(timer); timer = null; host.querySelector('[data-a="run"]').textContent = "▶ Run"; };
    const color = x => PALETTE[x] || EXTRA[P.dom.indexOf(x) % EXTRA.length];
    function build() {
      stop();
      const err = host.querySelector(".asv-err");
      try { P = parse(ta.value); err.hidden = true; } catch (e) { err.hidden = false; err.textContent = "⚠️ " + e.message; return; }
      ev = solve(P, opt("var").value, opt("val").value, opt("inf").value); i = 0; draw();
    }
    function draw() {
      const e = ev[i] || { t: "start", A: {}, D: Object.fromEntries(P.vars.map(v => [v, P.dom.slice()])) };
      const backtracks = ev.slice(0, i + 1).filter(x => x.t === "backtrack").length;
      const assigns = ev.slice(0, i + 1).filter(x => x.t === "assign").length;
      host.querySelector(".cspv-count").textContent = `Step ${i + 1} / ${ev.length} · ${assigns} assignments · ${backtracks} backtracks`;
      // graph
      const svg = host.querySelector(".cspv-svg"), W = 520, H = 360, pad = 46;
      const xs = P.vars.map(v => P.pos[v][0]), ys = P.vars.map(v => P.pos[v][1]);
      const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
      const X = v => pad + (x1 === x0 ? 0.5 : (P.pos[v][0] - x0) / (x1 - x0)) * (W - 2 * pad);
      const Y = v => H - pad - (y1 === y0 ? 0.5 : (P.pos[v][1] - y0) / (y1 - y0)) * (H - 2 * pad);
      const focus = e.v, bad = new Set(e.bad || []);
      let s = "";
      for (const [a, b] of P.edges) {
        const hot = (focus === a && bad.has(b)) || (focus === b && bad.has(a)) || (e.fail && ((a === focus && b === e.fail) || (b === focus && a === e.fail)));
        s += `<line x1="${X(a)}" y1="${Y(a)}" x2="${X(b)}" y2="${Y(b)}" class="ce${hot ? " hot" : ""}"/>`;
      }
      for (const v of P.vars) {
        const val = e.A[v];
        const tryVal = e.t === "conflict" && v === e.v ? e.x : null;
        const fill = val ? color(val) : tryVal ? color(tryVal) : "var(--surface-2)";
        const cls = `cn${v === focus ? " focus" : ""}${v === e.fail ? " wipe" : ""}${tryVal ? " trying" : ""}`;
        const doms = (e.D[v] || []).map((x, k) => `<tspan fill="${color(x)}">${esc(x)}</tspan>`).join(" ");
        s += `<g class="${cls}"><circle cx="${X(v)}" cy="${Y(v)}" r="22" fill="${fill}"/><text x="${X(v)}" y="${Y(v) + 5}" class="cl">${esc(v)}</text>
          <text x="${X(v)}" y="${Y(v) + 38}" class="cd">${val ? "= " + esc(val) : "{" + doms + "}"}</text></g>`;
      }
      svg.innerHTML = s;
      // narration
      const A = e.A, n = host.querySelector(".cspv-narr");
      const t = {
        start: () => `<p><b>Start:</b> nothing is assigned, and every variable can take ${P.dom.join(", ")}. Press <b>Step ▶</b>.</p>`,
        select: () => `<p>Choose <b>${e.v}</b> next, because ${e.why}.</p>${e.lcv ? `<p class="muted">${e.lcv}</p>` : ""}`,
        conflict: () => `<p>Try <b>${e.v} = ${e.x}</b>: ❌ it clashes with ${e.bad.map(b => `${b} = ${A[b]}`).join(", ")} (neighbours must differ). Try the next value.</p>`,
        assign: () => `<p>✅ <b>${e.v} = ${e.x}</b> is consistent.</p>` + (Object.keys(e.pruned).length ? `<p>${opt("inf").value === "fc" ? "Forward checking" : "AC-3"} removes: ${Object.entries(e.pruned).map(([k, v]) => `${k} −{${v.join(", ")}}`).join("; ")}.</p>` : "") + (e.fail ? `<p class="bad">💥 <b>${e.fail}</b> has no values left, so this assignment can't work: undo it now (no need to go deeper).</p>` : ""),
        undo: () => `<p>↩️ Undo <b>${e.v} = ${e.x}</b> and try ${e.v}'s next value.</p>`,
        backtrack: () => `<p class="bad">⏪ <b>${e.v}</b> has no values left that work: <b>backtrack</b> to the previous variable.</p>`,
        solution: () => `<p class="good">🏁 <b>Solution:</b> ${P.vars.map(v => `${v} = ${A[v]}`).join(", ")}.</p>`,
        nosolution: () => `<p class="bad">No solution exists with these colours.</p>`,
      }[e.t]();
      n.innerHTML = t;
      // domain table
      host.querySelector(".cspv-doms").innerHTML = `<h5>Assignment and domains after this step</h5><table class="asv-tab"><tr>${P.vars.map(v => `<th>${esc(v)}</th>`).join("")}</tr>
        <tr>${P.vars.map(v => `<td class="${v === focus ? "foc" : ""}">${v in A ? `<b>${esc(A[v])}</b>` : "{" + (e.D[v] || []).join(",") + "}"}</td>`).join("")}</tr></table>`;
    }
    const step = d => { i = Math.max(0, Math.min(ev.length - 1, i + d)); draw(); if (i === ev.length - 1) stop(); };
    host.querySelector('[data-a="step"]').onclick = () => step(1);
    host.querySelector('[data-a="back"]').onclick = () => step(-1);
    host.querySelector('[data-a="reset"]').onclick = () => { stop(); i = 0; draw(); };
    host.querySelector('[data-a="run"]').onclick = () => {
      if (timer) return stop();
      if (i >= ev.length - 1) i = 0;
      host.querySelector('[data-a="run"]').textContent = "⏸ Pause";
      timer = setInterval(() => step(1), +opt("speed").value);
    };
    ["var", "val", "inf"].forEach(k => (opt(k).onchange = build));
    ta.addEventListener("input", () => { clearTimeout(ta._t); ta._t = setTimeout(build, 400); });
    build();
  }
  window.Widgets = Object.assign(window.Widgets || {}, { "csp-map": (el, body) => mount(el, body) });
  window.CSPCore = { parse, solve };
})();
