"""Build the Lab Mid Prep error-finding pages.

Each topic lives in tools/prep/errors/<topic>.py and defines SLUG, TITLE, INTRO and
PROBLEMS, where every problem is

    P(title, level, task, fixed_code, [(line, buggy_line, why), ...], stdin=None)

`fixed_code` is the CORRECT program. Each error replaces line `line` (1-based, in
the fixed code) with `buggy_line` (may contain "\\n" to become several lines, or
be "" to delete the line). The buggy program is derived from them, so the line
numbers in the answer table are always right.

Every problem is verified before it is written:
  * the fixed code must run without errors (with its stdin);
  * the buggy code must fail to compile, raise, or print something different.
What the buggy code does when run is recorded in the answer.

    python tools/prep/build_errors.py            # all topics
    python tools/prep/build_errors.py loops      # one topic
"""
import glob, os, subprocess, sys, tempfile, textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))


def P(title, level, task, code, errors, stdin=None):
    return dict(title=title, level=level, task=task, code=code, errors=errors, stdin=stdin)


def run(code, stdin):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "prog.py")
        open(f, "w").write(code)
        try:
            r = subprocess.run([sys.executable, f], input=(stdin or ""), capture_output=True, text=True, timeout=10, cwd=d)
        except subprocess.TimeoutExpired:
            return "timeout", "", "TIMEOUT (the program never finishes)"
        if r.returncode == 0:
            return "ok", r.stdout, ""
        err = [l for l in r.stderr.strip().splitlines() if l.strip()]
        line = next((l for l in reversed(err) if 'File "' in l and "prog.py" in l), "")
        ln = line.split("line ")[-1].split(",")[0] if "line " in line else "?"
        kind = "syntax" if any(x in r.stderr for x in ("SyntaxError", "IndentationError", "TabError")) else "runtime"
        return kind, r.stdout, f"{err[-1] if err else 'error'} (line {ln})"


def stdin_flag(s):
    if not s:
        return ""
    return " in:" + ";".join(x.replace(" ", "+") for x in s.split("\n"))


def cell(s):
    if not s.strip():
        return "*(nothing)*"
    return "<br>".join(f"`{x.replace('|', '\\|')}`" if x.strip() else "" for x in s.split("\n"))


def build(mod_path):
    ns = {"P": P}
    exec(open(mod_path).read(), ns)
    rank = {"basic": 0, "medium": 1, "hard": 2}
    probs, out, problems = sorted(ns["PROBLEMS"], key=lambda p: rank[p["level"]]), [], []   # stable: Basic → Medium → Hard
    out.append(f"# 🐞 Error finding · {ns['TITLE']}\n")
    out.append(ns["INTRO"].strip() + "\n")
    out.append(""":::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::
""")
    out.append("## Problems\n")
    for k, p in enumerate(probs, 1):
        fixed = textwrap.dedent(p["code"]).strip("\n")
        lines = fixed.split("\n")
        span = lambda e: (e[0], e[0]) if isinstance(e[0], int) else tuple(e[0])
        errs = sorted(p["errors"], key=lambda e: span(e)[0])
        bug = list(lines)
        for e in sorted(errs, key=lambda e: -span(e)[0]):
            a, b = span(e)
            assert 1 <= a <= b <= len(lines), (p["title"], a, b)
            bug[a - 1:b] = [] if e[1] == "" else e[1].split("\n")
        bug_code = "\n".join(bug)
        st = p["stdin"]
        kf, outf, ef = run(fixed, st)
        if kf != "ok":
            problems.append(f"{ns['SLUG']} #{k} '{p['title']}': FIXED code fails: {ef}")
            continue
        kb, outb, eb = run(bug_code, st)
        if kb == "ok" and outb == outf:
            problems.append(f"{ns['SLUG']} #{k} '{p['title']}': buggy code behaves the same as the fixed code")
            continue
        # map each error to its line in the BUGGY program
        shift, rows = 0, []
        for e in errs:
            (a, b), bad, why = span(e), e[1], e[2]
            n_bad = 0 if bad == "" else len(bad.split("\n"))
            bl = a + shift
            where = (str(bl) if n_bad <= 1 else f"{bl}–{bl + n_bad - 1}") if n_bad else (f"missing (line {bl})" if a == b else f"missing (lines {bl}–{bl + b - a})")
            rows.append((where, bad, "\n".join(lines[a - 1:b]), why))
            shift += n_bad - (b - a + 1)
        def clip(t):
            ls = t.rstrip().split("\n")
            return "\n".join(ls[:6] + ([f"… ({len(ls) - 6} more lines)"] if len(ls) > 6 else [])) if t.strip() else "(nothing)"
        if kb == "ok":
            happens = f"It runs, but prints the wrong thing:\n\n```text\n{clip(outb)}\n```\n\ninstead of\n\n```text\n{clip(outf)}\n```"
        elif kb == "timeout":
            happens = "It **never finishes** (an infinite loop)."
        else:
            happens = f"Python stops with **`{eb}`**." + (" That's a **syntax** error: nothing runs at all, because Python checks the whole file before running it." if kb == "syntax" else " That's a **runtime** error: the lines before it did run.")
        n = len(errs)
        out.append(f":::problem {p['level']} | {p['title']} | {n} error{'s' if n > 1 else ''}")
        out.append(f"**Task:** {p['task'].strip()}\n")
        out.append(f"```python bug{stdin_flag(st)}\n{bug_code}\n```")
        if st:
            out.append(f"\nInput typed by the user: " + " ".join(f"`{x}`" for x in st.split("\n")))
        out.append(f"\nExpected output (after fixing):\n\n```text\n{outf.rstrip()}\n```")
        out.append(f":::hint\nThere {'are' if n > 1 else 'is'} **{n}** error{'s' if n > 1 else ''}. Check line{'s' if n > 1 else ''} " + ", ".join(str(r[0]) for r in rows) + ".")
        out.append(":::errors")
        out.append(f"<p class=\"err-run\"><b>If you run the buggy code:</b></p>\n\n{happens}\n")
        out.append("| Line | Buggy | Fixed | Why |\n|---|---|---|---|")
        for bl, bad, good, why in rows:
            out.append(f"| {bl} | {cell(bad)} | {cell(good)} | {why.replace('|', '\\|')} |")
        out.append(f":::fixed\n```python{stdin_flag(st)}\n{fixed}\n```")
        out.append(":::end\n")
    open(os.path.join(ROOT, "content", ns["SLUG"] + ".md"), "w").write("\n".join(out))
    return len(probs) - len(problems), len(probs), problems


if __name__ == "__main__":
    want = sys.argv[1:]
    files = sorted(glob.glob(os.path.join(HERE, "errors", "*.py")))
    total_bad = 0
    for f in files:
        name = os.path.basename(f)[:-3]
        if want and name not in want:
            continue
        ok, n, probs = build(f)
        print(f"{name}: {ok}/{n} OK")
        for x in probs:
            print("  !", x)
        total_bad += len(probs)
    sys.exit(1 if total_bad else 0)
