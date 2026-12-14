"""Build the Lab Mid Prep "surprise" write-a-program pages from tools/prep/surprise/*.py.

Each file defines SLUG, TITLE, INTRO and PROGS = [S(title, level, task, solution, tests, explain, starter=None)].
The starter is generated from the solution: every top-level `def`/`class` header with a `pass`
body, plus the solution's top-level example `print(...)` lines. Run tools/check.py afterwards:
it proves every solution passes its tests.
"""
import glob, os, re, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


# Test helper for programs that use input()/print(): run_io(main, ["3", "4"]) feeds the
# answers to input() and returns everything main() printed.
IO_HELPER = """import builtins, io, contextlib
def run_io(fn, answers):
    it = iter(answers)
    real = builtins.input
    builtins.input = lambda prompt="": next(it)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            fn()
    finally:
        builtins.input = real
    return buf.getvalue()
"""


def S(title, level, task, solution, tests, explain, starter=None, io=False):
    if io:
        tests = IO_HELPER + textwrap.dedent(tests)
    return dict(title=title, level=level, task=task, solution=solution, tests=tests, explain=explain, starter=starter)


def make_starter(sol):
    out, lines = [], sol.split("\n")
    for i, l in enumerate(lines):
        if re.match(r"^(def|class) ", l):
            if l.startswith("class"):
                out += [l, "    # write the methods here", "    pass", ""]
            else:
                out += [l, "    # write your code here", "    pass", ""]
        elif re.match(r"^(import|from) ", l):
            out.append(l)
    demo = [l for l in lines if re.match(r"^print\(", l)]
    if demo:
        out += [""] + demo
    s = "\n".join(out).strip()
    return re.sub(r"\n{3,}", "\n\n", s)


def build(path):
    ns = {"S": S}
    exec(open(path).read(), ns)
    md = [f"# 🎁 Surprise · {ns['TITLE']}\n", ns["INTRO"].strip() + "\n",
          ":::tip How to use this page\nRead the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.\n:::\n",
          "## Questions\n"]
    for p in ns["PROGS"]:
        sol = textwrap.dedent(p["solution"]).strip("\n")
        tests = textwrap.dedent(p["tests"]).strip("\n")
        starter = textwrap.dedent(p["starter"]).strip("\n") if p["starter"] else make_starter(sol)
        md += [f":::program {p['level']} | {p['title']} | Exam practice", textwrap.dedent(p["task"]).strip(),
               ":::starter", f"```python norun\n{starter}\n```", ":::tests", f"```python norun\n{tests}\n```",
               ":::solution", f"```python\n{sol}\n```", ":::explain", textwrap.dedent(p["explain"]).strip(), ":::end\n"]
    open(os.path.join(ROOT, "content", ns["SLUG"] + ".md"), "w").write("\n".join(md))
    return ns["SLUG"], len(ns["PROGS"])


if __name__ == "__main__":
    want = sys.argv[1:]
    for f in sorted(glob.glob(os.path.join(HERE, "surprise", "*.py"))):
        name = os.path.basename(f)[:-3]
        if want and name not in want:
            continue
        print(*build(f))
