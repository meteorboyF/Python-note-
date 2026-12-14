// Course map. Every topic has a Markdown file at content/<slug>.md
window.PARTS = [
  {
    id: "foundations", title: "Part 1 · Python Foundations",
    blurb: "How Python really thinks: names, objects, flow, functions and the tools every program uses.",
    topics: [
      { slug: "variables", title: "Variables & Data Types", desc: "Names vs objects, types, mutability, the memory model." },
      { slug: "io-basics", title: "Input, Output & f-strings", desc: "print() in depth, input() and type conversion, validating input, f-string formatting.", isNew: true },
      { slug: "operators", title: "Operators & Expressions", desc: "Floor division, short-circuiting, precedence, walrus, bitwise.", isNew: true },
      { slug: "control-flow", title: "Control Flow", desc: "if/elif, loops, loop-else, break/continue, match-case." },
      { slug: "functions", title: "Functions", desc: "Parameters, *args/**kwargs, defaults, lambda, LEGB scope, recursion." },
      { slug: "closures-decorators", title: "Closures & Decorators", desc: "First-class functions, closures, late binding, decorators.", isNew: true },
      { slug: "iterators-generators", title: "Iterators & Generators", desc: "The iterator protocol, yield, lazy pipelines, itertools.", isNew: true },
      { slug: "comprehensions", title: "Comprehensions & Unpacking", desc: "List/dict/set comprehensions, generator expressions, star unpacking." },
      { slug: "exceptions", title: "Exceptions & Context Managers", desc: "try/except/else/finally, custom errors, with-statements.", isNew: true },
      { slug: "files-stdlib", title: "Files, Modules & Standard Library", desc: "File I/O, pathlib, json, csv, datetime, imports, packages.", isNew: true },
      { slug: "builtins", title: "Built-ins You Must Know", desc: "map, filter, zip, enumerate, sorted, any/all, functools." },
    ],
  },
  {
    id: "oop", title: "Part 2 · Object-Oriented Python",
    blurb: "Classes from first principles to metaclasses — the way Python's own objects are built.",
    topics: [
      { slug: "oop-classes", title: "Classes & Objects", desc: "class, __init__, self, instance vs class attributes, lookup.", isNew: true },
      { slug: "oop-methods", title: "Methods & Properties", desc: "Instance, class and static methods; @property.", isNew: true },
      { slug: "oop-pillars", title: "The Four Pillars", desc: "Encapsulation, inheritance, polymorphism, abstraction (abc).", isNew: true },
      { slug: "oop-inheritance", title: "Inheritance, super() & MRO", desc: "Multiple inheritance, C3 linearisation, mixins.", isNew: true },
      { slug: "oop-dunder", title: "Dunder (Magic) Methods", desc: "__repr__, __eq__/__hash__, containers, operators, __call__.", isNew: true },
      { slug: "oop-modern", title: "Modern OOP", desc: "dataclasses, __slots__, Enum, typing & Protocol, composition.", isNew: true },
      { slug: "oop-advanced", title: "Advanced OOP & Design Patterns", desc: "Descriptors, metaclasses, Singleton, Factory, Strategy, Observer.", isNew: true },
    ],
  },
  {
    id: "ds", title: "Part 3 · Data Structures",
    blurb: "Every built-in container in depth, then the classic structures interviewers love.",
    topics: [
      { slug: "lists", title: "Lists", desc: "Dynamic arrays, slicing, methods, sorting, copies." },
      { slug: "tuples", title: "Tuples", desc: "Immutability, packing/unpacking, namedtuple, keys." },
      { slug: "dicts", title: "Dictionaries", desc: "Hash tables, defaultdict, Counter, dispatch tables." },
      { slug: "sets", title: "Sets & Frozensets", desc: "Set algebra, O(1) membership, dedupe patterns." },
      { slug: "strings", title: "Strings & Regex", desc: "Formatting, methods, regex, bytes & Unicode." },
      { slug: "stacks-queues", title: "Stacks & Queues", desc: "deque, BFS/DFS, monotonic stack & deque." },
      { slug: "heaps", title: "Heaps & Priority Queues", desc: "heapq, top-K, k-way merge, two heaps, Dijkstra." },
      { slug: "linked-lists", title: "Linked Lists", desc: "Singly/doubly, Floyd's cycle, reversal, LRU cache." },
      { slug: "trees", title: "Trees", desc: "Traversals, BST, AVL, LCA, Trie, segment tree." },
      { slug: "graphs", title: "Graphs", desc: "BFS/DFS, topological sort, union-find, shortest paths, MST.", isNew: true },
    ],
  },
  {
    id: "algo", title: "Part 4 · Algorithms & Patterns",
    blurb: "The thinking tools that turn 'I have no idea' into 'oh, this is a sliding window'.",
    topics: [
      { slug: "big-o", title: "Big-O & Complexity", desc: "Time/space, amortised cost, the cost of Python built-ins.", isNew: true },
      { slug: "search-sort", title: "Searching & Sorting", desc: "Binary search, bisect, merge/quick/counting sort.", isNew: true },
      { slug: "patterns", title: "Problem-Solving Patterns", desc: "Two pointers, sliding window, prefix sums, hashing, intervals." },
      { slug: "recursion-backtracking", title: "Recursion & Backtracking", desc: "Recursion trees, subsets, permutations, N-Queens.", isNew: true },
      { slug: "dynamic-programming", title: "Dynamic Programming", desc: "Memoisation, tabulation, knapsack, LIS, LCS, edit distance.", isNew: true },
      { slug: "greedy-bits", title: "Greedy & Bit Manipulation", desc: "Exchange arguments, intervals, XOR tricks, masks.", isNew: true },
    ],
  },
  {
    id: "data", title: "Part 5 · Data Science Stack",
    blurb: "NumPy, Pandas and Matplotlib — the trio behind nearly every ML project.",
    topics: [
      { slug: "numpy", title: "NumPy", desc: "ndarrays, views vs copies, indexing, broadcasting, vectorisation." },
      { slug: "pandas-basics", title: "Pandas I · Fundamentals", desc: "Series/DataFrame, loc/iloc, missing data, cleaning, groupby." },
      { slug: "pandas-reshape", title: "Pandas II · Merge, Reshape, Time", desc: "merge/concat, pivot/melt, MultiIndex, resample, rolling." },
      { slug: "pandas-ml", title: "Pandas III · ML Pipelines", desc: "Feature engineering, validation, EDA, performance." },
      { slug: "matplotlib", title: "Matplotlib", desc: "Figure/Axes anatomy, every plot type, styling, layouts, ML plots.", isNew: true },
    ],
  },
  {
    id: "pro", title: "Part 6 · Pro Python",
    blurb: "What separates code that works from code a senior engineer approves.",
    topics: [
      { slug: "pro-python", title: "Pythonic Code, Typing, Testing & Concurrency", desc: "Idioms, PEP 8, type hints, pytest, venv, threads/processes/asyncio.", isNew: true },
    ],
  },
  {
    id: "practice", title: "Part 7 · Practice Sets",
    blurb: "Topic-wise drills with your inputs and expected outputs. Write the code, run the tests, step through the solution.",
    topics: [
      { slug: "practice-lists", title: "Practice · Lists", desc: "16 problems: dedupe, filter, rotate, flatten, normalise, running totals.", isNew: true },
      { slug: "practice-tuples", title: "Practice · Tuples", desc: "15 problems: unpacking, sorting records, zip(*), all/any, slicing.", isNew: true },
      { slug: "practice-dicts", title: "Practice · Dictionaries", desc: "15 problems: counting, merging, inverting, grouping, safe lookups.", isNew: true },
      { slug: "practice-oop", title: "Practice · OOP Classes", desc: "16 write-the-class problems: static/class methods, __str__, objects working together.", isNew: true },
      { slug: "practice-data", title: "Practice · NumPy → Pandas → Matplotlib", desc: "16 mini data projects: compute with NumPy, tabulate with pandas, chart with Matplotlib.", isNew: true },
    ],
  },
  {
    id: "ai", title: "Part 8 · AI Search",
    blurb: "Informed search for the AI course: heuristics, A*, and the Offline 01 assignment solved and visualised.",
    topics: [
      { slug: "astar", title: "A* Search", desc: "g, h, f; admissible and consistent heuristics; graph and grid visualisers; Offline 01 solved.", isNew: true },
    ],
  },
];
// ---- Lab Mid Prep: exam practice, shown as tabs (not numbered as chapters)
window.PREP_TABS = [
  { id: "errors", title: "🐞 Error finding", blurb: "15 buggy programs for each of 13 basic-Python topics: find every error, then check the line-by-line answer and the corrected code.",
    topics: [
      ["prep-errors-variables", "Variables & types"], ["prep-errors-input", "Input"], ["prep-errors-output", "Output: print & f-strings"],
      ["prep-errors-operators", "Operators"], ["prep-errors-conditions", "Conditions (if / elif / else)"], ["prep-errors-loops", "Loops"],
      ["prep-errors-strings", "Strings"], ["prep-errors-lists", "Lists"], ["prep-errors-tuples", "Tuples"], ["prep-errors-dicts", "Dictionaries"],
      ["prep-errors-sets", "Sets"], ["prep-errors-functions", "Functions"], ["prep-errors-classes", "Classes & objects (OOP)"],
    ] },
  { id: "astar", title: "⭐ A* simulation & pseudocode", blurb: "The pseudocode to memorise and fully worked simulations in exam format.", topics: [["prep-astar", "A* simulation & pseudocode"]] },
  { id: "csp", title: "🧩 CSP simulation & pseudocode", blurb: "Backtracking, MRV / degree / LCV, forward checking and AC-3, with an interactive simulator.", topics: [["prep-csp", "CSP simulation & pseudocode"]] },
  { id: "theory", title: "📝 Theory: short answers", blurb: "A* and CSP theory and optimisation questions from your slides, each with an answer of about three lines.", topics: [["prep-theory", "Theory: short answers"]] },
  { id: "surprise", title: "🎁 Surprise: write a program", blurb: "10 write-a-program questions per topic, each with a test judge and a worked answer.",
    topics: [
      ["prep-surprise-basics", "Loops & numbers"], ["prep-surprise-io", "Input & output"], ["prep-surprise-conditions", "Conditions"],
      ["prep-surprise-strings", "Strings"], ["prep-surprise-lists", "Lists"], ["prep-surprise-tuples", "Tuples"],
      ["prep-surprise-dicts", "Dictionaries"], ["prep-surprise-sets", "Sets"], ["prep-surprise-functions", "Functions & recursion"],
      ["prep-surprise-classes", "Classes & objects (OOP)"], ["prep-surprise-astar", "A* programs"], ["prep-surprise-csp", "CSP programs"],
    ] },
];
window.PARTS.push({
  id: "prep", title: "🎯 Lab Mid Prep", prep: true, blurb: "Exam practice: error finding, A*, CSP and surprise write-a-program questions.",
  topics: window.PREP_TABS.flatMap(tab => tab.topics.map(([slug, title]) => ({ slug, title, desc: tab.blurb, tab: tab.id }))),
});
window.ALL_TOPICS = window.PARTS.flatMap((p, pi) => p.topics.map(t => ({ ...t, part: p })));
let _n = 0;
window.ALL_TOPICS.forEach(t => (t.n = t.part.prep ? null : ++_n));
