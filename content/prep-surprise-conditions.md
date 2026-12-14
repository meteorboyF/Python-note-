# 🎁 Surprise · Conditions

Programs built around `if` / `elif` / `else`, comparisons and `and` / `or` / `not`.

:::tip How to use this page
Read the task, write the program in the editor, and press **▶ Run tests**. A failing test shows what your code returned. Only then open **✅ Solution** and the explanation. The examples in the starter print the expected answer in a comment.
:::

## Questions

:::program basic | Positive, negative or zero | Exam practice
Write `sign(n)` returning `"positive"`, `"negative"` or `"zero"`.
:::starter
```python norun
def sign(n):
    # write your code here
    pass

print(sign(-4))   # negative
```
:::tests
```python norun
assert sign(5) == "positive" and sign(-4) == "negative" and sign(0) == "zero"
```
:::solution
```python
def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"

print(sign(-4))   # negative
```
:::explain
Three cases need `if`, `elif` and `else`. Exactly one branch runs.
:::end

:::program basic | Largest of three | Exam practice
Write `largest(a, b, c)` without using `max`.
:::starter
```python norun
def largest(a, b, c):
    # write your code here
    pass

print(largest(4, 9, 2))   # 9
```
:::tests
```python norun
assert largest(4, 9, 2) == 9 and largest(9, 4, 2) == 9 and largest(1, 2, 3) == 3
assert largest(5, 5, 1) == 5 and largest(-1, -7, -3) == -1
```
:::solution
```python
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c

print(largest(4, 9, 2))   # 9
```
:::explain
`a` must beat **both** others (`and`). If it doesn't, the answer is the bigger of b and c.
:::end

:::program basic | Leap year | Exam practice
Write `is_leap(year)`: divisible by 4 and not by 100, unless divisible by 400.
:::starter
```python norun
def is_leap(year):
    # write your code here
    pass

print(is_leap(2024), is_leap(1900), is_leap(2000))   # True False True
```
:::tests
```python norun
assert is_leap(2024) and is_leap(2000) and is_leap(1996)
assert not is_leap(1900) and not is_leap(2023)
```
:::solution
```python
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

print(is_leap(2024), is_leap(1900), is_leap(2000))   # True False True
```
:::explain
A rule with an exception and an exception to the exception. Brackets make the grouping clear: `(div by 4 and not by 100) or div by 400`.
:::end

:::program basic | Grade from marks | Exam practice
Write `grade(mark)`: A (80–100), B (70–79), C (60–69), D (50–59), F (below 50), and `"Invalid"` outside 0–100.
:::starter
```python norun
def grade(mark):
    # write your code here
    pass

print(grade(85), grade(49), grade(101))   # A F Invalid
```
:::tests
```python norun
assert [grade(m) for m in (100, 80, 79, 70, 60, 50, 49, 0)] == ["A", "A", "B", "B", "C", "D", "F", "F"]
assert grade(-1) == "Invalid" and grade(101) == "Invalid"
```
:::solution
```python
def grade(mark):
    if mark < 0 or mark > 100:
        return "Invalid"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"

print(grade(85), grade(49), grade(101))   # A F Invalid
```
:::explain
Check invalid input **first**, then the cutoffs from high to low. The tests hit every boundary (80, 79, 70, …).
:::end

:::program medium | Triangle type | Exam practice
Write `triangle(a, b, c)` returning `"not a triangle"`, `"equilateral"`, `"isosceles"` or `"scalene"`.
:::starter
```python norun
def triangle(a, b, c):
    # write your code here
    pass

print(triangle(3, 3, 3), triangle(3, 4, 5), triangle(1, 2, 3))
```
:::tests
```python norun
assert triangle(3, 3, 3) == "equilateral"
assert triangle(3, 3, 5) == "isosceles" and triangle(5, 3, 3) == "isosceles"
assert triangle(3, 4, 5) == "scalene"
assert triangle(1, 2, 3) == "not a triangle" and triangle(1, 1, 5) == "not a triangle"
```
:::solution
```python
def triangle(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return "not a triangle"
    if a == b == c:
        return "equilateral"
    if a == b or b == c or a == c:
        return "isosceles"
    return "scalene"

print(triangle(3, 3, 3), triangle(3, 4, 5), triangle(1, 2, 3))
```
:::explain
Check validity first (every pair of sides must be longer than the third). Each `return` ends the function, so plain `if`s work like `elif` here.
:::end

:::program medium | Ticket price | Exam practice
Write `ticket(age, student)`: under 5 free; 5–17 costs 50; 18+ costs 100, but students pay half.
:::starter
```python norun
def ticket(age, student):
    # write your code here
    pass

print(ticket(4, False), ticket(17, True), ticket(20, True), ticket(30, False))   # 0 50 50 100
```
:::tests
```python norun
assert ticket(4, False) == 0 and ticket(5, False) == 50 and ticket(17, False) == 50
assert ticket(18, False) == 100 and ticket(18, True) == 50 and ticket(65, False) == 100
```
:::solution
```python
def ticket(age, student):
    if age < 5:
        return 0
    elif age < 18:
        return 50
    elif student:
        return 50
    else:
        return 100

print(ticket(4, False), ticket(17, True), ticket(20, True), ticket(30, False))   # 0 50 50 100
```
:::explain
Order the age bands from youngest up, and only check the student discount for adults.
:::end

:::program medium | FizzBuzz word | Exam practice
Write `fizzbuzz(n)` returning `"FizzBuzz"` (divisible by 3 and 5), `"Fizz"` (by 3), `"Buzz"` (by 5), or the number as a string.
:::starter
```python norun
def fizzbuzz(n):
    # write your code here
    pass

print([fizzbuzz(i) for i in range(1, 16)])
```
:::tests
```python norun
assert [fizzbuzz(i) for i in (1, 3, 5, 9, 10, 15, 30)] == ["1", "Fizz", "Buzz", "Fizz", "Buzz", "FizzBuzz", "FizzBuzz"]
```
:::solution
```python
def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    return str(n)

print([fizzbuzz(i) for i in range(1, 16)])
```
:::explain
The most specific case (divisible by both) must be checked **first**, or `Fizz` would catch 15.
:::end

:::program medium | Electricity bill | Exam practice
Write `bill(units)`: the first 100 units cost 5 each, the next 100 cost 7 each, and anything above 200 costs 10 each.
:::starter
```python norun
def bill(units):
    # write your code here
    pass

print(bill(50), bill(150), bill(250))   # 250 850 1700
```
:::tests
```python norun
assert bill(0) == 0 and bill(100) == 500 and bill(150) == 850
assert bill(200) == 1200 and bill(250) == 1700
```
:::solution
```python
def bill(units):
    if units <= 100:
        return units * 5
    elif units <= 200:
        return 100 * 5 + (units - 100) * 7
    else:
        return 100 * 5 + 100 * 7 + (units - 200) * 10

print(bill(50), bill(150), bill(250))   # 250 850 1700
```
:::explain
Slab pricing: each band adds its own rate for the units that fall in it. Check the boundaries (100, 200) carefully.
:::end

:::program hard | Quadrant of a point | Exam practice
Write `quadrant(x, y)` returning `"Q1"`–`"Q4"`, `"x-axis"`, `"y-axis"` or `"origin"`.
:::starter
```python norun
def quadrant(x, y):
    # write your code here
    pass

print(quadrant(3, 4), quadrant(-2, -1), quadrant(0, 5))   # Q1 Q3 y-axis
```
:::tests
```python norun
assert [quadrant(*p) for p in ((3, 4), (-3, 4), (-3, -4), (3, -4))] == ["Q1", "Q2", "Q3", "Q4"]
assert quadrant(0, 0) == "origin" and quadrant(0, 5) == "y-axis" and quadrant(5, 0) == "x-axis"
```
:::solution
```python
def quadrant(x, y):
    if x == 0 and y == 0:
        return "origin"
    if x == 0:
        return "y-axis"
    if y == 0:
        return "x-axis"
    if x > 0:
        return "Q1" if y > 0 else "Q4"
    return "Q2" if y > 0 else "Q3"

print(quadrant(3, 4), quadrant(-2, -1), quadrant(0, 5))   # Q1 Q3 y-axis
```
:::explain
Handle the special cases (origin, axes) first, then split on the sign of x and of y. A conditional expression keeps the last two cases short.
:::end

:::program hard | Login check | Exam practice
Write `login(user, password, attempts)`: return `"locked"` after 3 or more failed attempts, `"welcome"` for user `admin` with password `abc123` (the user name ignores case), otherwise `"wrong"`.
:::starter
```python norun
def login(user, password, attempts):
    # write your code here
    pass

print(login("Admin", "abc123", 0), login("admin", "x", 1), login("admin", "abc123", 3))   # welcome wrong locked
```
:::tests
```python norun
assert login("Admin", "abc123", 0) == "welcome"
assert login(" ADMIN ", "abc123", 2) == "welcome"
assert login("admin", "ABC123", 0) == "wrong" and login("bob", "abc123", 0) == "wrong"
assert login("admin", "abc123", 3) == "locked"
```
:::solution
```python
def login(user, password, attempts):
    if attempts >= 3:
        return "locked"
    if user.strip().lower() == "admin" and password == "abc123":
        return "welcome"
    return "wrong"

print(login("Admin", "abc123", 0), login("admin", "x", 1), login("admin", "abc123", 3))   # welcome wrong locked
```
:::explain
The lock check comes first (even a correct password is refused). The user name is normalised, but the password is compared exactly: passwords are case-sensitive.
:::end
