# 🎁 Surprise · Input & output

Programs that **read with `input()` and print the answer**: the most likely surprise question. Each one is written as a function `main()`. The tests call `main()`, type the answers for it, and compare what it prints, so **don't call `main()` yourself** and don't print anything extra. (You don't need a prompt text inside `input()`, but it's fine if you add one: the tests ignore it.)

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Sum of two numbers | Exam practice
Read two whole numbers (one per line) and print `Sum: <sum>`.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["3", "4"]).strip() == "Sum: 7"
assert run_io(main, ["-10", "25"]).strip() == "Sum: 15"
```
:::solution
```python
def main():
    a = int(input("First: "))
    b = int(input("Second: "))
    print("Sum:", a + b)
```
:::explain
`input()` returns a **string**, so convert each value with `int()` as soon as you read it, or `"3" + "4"` gives `34`.
:::end

:::program basic | Greeting | Exam practice
Read a name and print `Hello, <Name>!`, with the name stripped of spaces and capitalised.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["  ada  "]).strip() == "Hello, Ada!"
assert run_io(main, ["BOB"]).strip() == "Hello, Bob!"
```
:::solution
```python
def main():
    name = input("Name: ").strip().title()
    print(f"Hello, {name}!")
```
:::explain
Clean text input straight away: `.strip()` removes surrounding spaces and `.title()` capitalises. An f-string builds the output.
:::end

:::program basic | Rectangle area and perimeter | Exam practice
Read the width and height (decimals, one per line) and print `Area: <a>` and `Perimeter: <p>` on two lines, both with 2 decimals.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["2.5", "4"]) == "Area: 10.00\nPerimeter: 13.00\n"
assert run_io(main, ["1", "1"]) == "Area: 1.00\nPerimeter: 4.00\n"
```
:::solution
```python
def main():
    w = float(input())
    h = float(input())
    print(f"Area: {w * h:.2f}")
    print(f"Perimeter: {2 * (w + h):.2f}")
```
:::explain
`float()` accepts both `4` and `2.5`. The `:.2f` format spec always prints exactly two decimals.
:::end

:::program basic | Numbers on one line | Exam practice
The user types several whole numbers on **one line**, separated by spaces. Print their count, sum and maximum: `count=3 sum=12 max=7`.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["2 3 7"]).strip() == "count=3 sum=12 max=7"
assert run_io(main, ["  -5   10 "]).strip() == "count=2 sum=5 max=10"
```
:::solution
```python
def main():
    nums = list(map(int, input().split()))
    print(f"count={len(nums)} sum={sum(nums)} max={max(nums)}")
```
:::explain
`input().split()` gives a list of strings, and `map(int, …)` converts each one. `split()` with no argument also ignores extra spaces.
:::end

:::program medium | Celsius to Fahrenheit table | Exam practice
Read a whole number n and print the Celsius values 0, 10, …, up to n (step 10) with their Fahrenheit value, like `0 C = 32.0 F`.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["20"]) == "0 C = 32.0 F\n10 C = 50.0 F\n20 C = 68.0 F\n"
assert run_io(main, ["5"]) == "0 C = 32.0 F\n"
```
:::solution
```python
def main():
    n = int(input())
    for c in range(0, n + 1, 10):
        print(f"{c} C = {c * 9 / 5 + 32} F")
```
:::explain
`range(0, n + 1, 10)` includes n when it's a multiple of 10. Each loop pass prints one line.
:::end

:::program medium | Average until done | Exam practice
Read numbers (one per line) until the user types `done`, then print `Average: <avg>` with 1 decimal, or `No numbers` if none were given.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["10", "20", "45", "done"]).strip() == "Average: 25.0"
assert run_io(main, ["done"]).strip() == "No numbers"
```
:::solution
```python
def main():
    total = 0
    count = 0
    line = input()
    while line != "done":
        total += float(line)
        count += 1
        line = input()
    if count == 0:
        print("No numbers")
    else:
        print(f"Average: {total / count:.1f}")
```
:::explain
A **sentinel loop**: read once before the loop, and again at the end of each pass. Guard the division when nothing was entered.
:::end

:::program medium | Receipt | Exam practice
Read the number of items n, then n lines `name price` (e.g. `tea 20`). Print each item as `<name>: <price>` with 2 decimals, then `Total: <total>`.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["2", "tea 20", "cake 55.5"]) == "tea: 20.00\ncake: 55.50\nTotal: 75.50\n"
assert run_io(main, ["0"]) == "Total: 0.00\n"
```
:::solution
```python
def main():
    n = int(input())
    total = 0
    for _ in range(n):
        name, price = input().split()
        price = float(price)
        total += price
        print(f"{name}: {price:.2f}")
    print(f"Total: {total:.2f}")
```
:::explain
Read the count first, then loop that many times. Each line is split into two strings, and only the price is converted.
:::end

:::program medium | Validate a mark | Exam practice
Keep reading until the user types a whole number from 0 to 100. Print `Invalid` after each bad answer, then `Mark: <m>`.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["abc", "150", "87"]) == "Invalid\nInvalid\nMark: 87\n"
assert run_io(main, ["0"]) == "Mark: 0\n"
```
:::solution
```python
def main():
    while True:
        text = input("Mark: ").strip()
        if text.isdigit() and 0 <= int(text) <= 100:
            print("Mark:", int(text))
            return
        print("Invalid")
```
:::explain
`while True` with a `return` once the input is valid. `isdigit()` rejects letters and negative signs, and the range check rejects 150.
:::end

:::program hard | Times table | Exam practice
Read n and print the n × n multiplication table, each number right-aligned in width 4.
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["3"]) == "   1   2   3\n   2   4   6\n   3   6   9\n"
assert run_io(main, ["1"]) == "   1\n"
```
:::solution
```python
def main():
    n = int(input())
    for i in range(1, n + 1):
        print("".join(f"{i * j:4}" for j in range(1, n + 1)))
```
:::explain
One `print` per row. `f"{x:4}"` right-aligns a number in 4 characters, and `"".join(...)` glues the row's cells together.
:::end

:::program hard | Grade report | Exam practice
Read a student's name, then marks on one line. Print `<Name>: average <avg> grade <G>` with 2 decimals (A ≥ 80, B ≥ 70, C ≥ 60, else F).
:::starter
```python norun
def main():
    # write your code here
    pass
```
:::tests
```python norun
import builtins, io, contextlib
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

assert run_io(main, ["Nadia", "80 90 85"]).strip() == "Nadia: average 85.00 grade A"
assert run_io(main, ["Rafi", "60 59"]).strip() == "Rafi: average 59.50 grade F"
assert run_io(main, ["Cy", "70"]).strip() == "Cy: average 70.00 grade B"
```
:::solution
```python
def main():
    name = input().strip()
    marks = list(map(float, input().split()))
    avg = sum(marks) / len(marks)
    if avg >= 80:
        grade = "A"
    elif avg >= 70:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    else:
        grade = "F"
    print(f"{name}: average {avg:.2f} grade {grade}")
```
:::explain
Two reads: the name as text, and a line of numbers converted with `map(float, …)`. Then an `if/elif` ladder from the highest cutoff down.
:::end
