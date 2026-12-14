# 🐞 Error finding · Classes & objects

Errors in this topic: a **missing `self`** parameter, forgetting `self.` on attributes, `__init__` spelled wrong (`_init_`, `__int__`), calling a method without `()`, **class vs instance attributes**, `__str__` that prints instead of returning, and `__lt__` for sorting / priority queues (the A* `State` class!).

:::tip How to use this page
Read the task and the buggy code, then **write down every error** (line number, what's wrong, the fix) before you open the answer. The hint tells you how many errors there are. **▶ Run** on the buggy code shows the *first* error Python meets. Python stops there, so the others stay hidden until you fix it, exactly like in the exam.
:::

## Problems

:::problem basic | Missing self | 1 error
**Task:** Create a dog and print `Rex says woof`.

```python bug
class Dog:
    def __init__(self, name):
        self.name = name

    def bark():
        return self.name + " says woof"

d = Dog("Rex")
print(d.bark())
```

Expected output (after fixing):

```text
Rex says woof
```
:::hint
There is **1** error. Check line 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: Dog.bark() takes 0 positional arguments but 1 was given (line 9)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 5 | `    def bark():` | `    def bark(self):` | Every instance method needs **`self`** as its first parameter: `d.bark()` passes the object automatically (TypeError: takes 0 positional arguments but 1 was given). |
:::fixed
```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return self.name + " says woof"

d = Dog("Rex")
print(d.bark())
```
:::end

:::problem basic | Attribute without self | 2 errors
**Task:** Print the rectangle's area, 12.

```python bug
class Rect:
    def __init__(self, w, h):
        w = w
        self.h = h

    def area(self):
        return w * h

print(Rect(3, 4).area())
```

Expected output (after fixing):

```text
12
```
:::hint
There are **2** errors. Check lines 3, 7.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'w' is not defined (line 7)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 3 | `        w = w` | `        self.w = w` | Without `self.`, `w = w` only makes a **local variable** that vanishes after `__init__`. The object never gets a `w` (AttributeError later). |
| 7 | `        return w * h` | `        return self.w * self.h` | Inside a method, attributes must be read through `self.` (NameError: name 'w' is not defined). |
:::fixed
```python
class Rect:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

print(Rect(3, 4).area())
```
:::end

:::problem basic | Constructor name | 1 error
**Task:** Create a student and print `Nadia`.

```python bug
class Student:
    def _init_(self, name):
        self.name = name

s = Student("Nadia")
print(s.name)
```

Expected output (after fixing):

```text
Nadia
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: Student() takes no arguments (line 5)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `    def _init_(self, name):` | `    def __init__(self, name):` | The constructor is **`__init__`** with **two** underscores on each side. `_init_` is just an ordinary method, so `Student("Nadia")` gets an unexpected argument (TypeError). |
:::fixed
```python
class Student:
    def __init__(self, name):
        self.name = name

s = Student("Nadia")
print(s.name)
```
:::end

:::problem basic | Calling a method | 1 error
**Task:** Print the circle's area rounded to 2 decimals: 12.57.

```python bug
import math

class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

c = Circle(2)
print(round(c.area, 2))
```

Expected output (after fixing):

```text
12.57
```
:::hint
There is **1** error. Check line 11.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: type method doesn't define __round__ method (line 11)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 11 | `print(round(c.area, 2))` | `print(round(c.area(), 2))` | Without `()` you get the **method object**, not its result (TypeError: type method doesn't define __round__). |
:::fixed
```python
import math

class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

c = Circle(2)
print(round(c.area(), 2))
```
:::end

:::problem basic | __str__ must return | 1 error
**Task:** `print(p)` should show `Point(3, 4)`.

```python bug
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        print(f"Point({self.x}, {self.y})")

p = Point(3, 4)
print(p)
```

Expected output (after fixing):

```text
Point(3, 4)
```
:::hint
There is **1** error. Check line 7.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: __str__ returned non-string (type NoneType) (line 10)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 7 | `        print(f"Point({self.x}, {self.y})")` | `        return f"Point({self.x}, {self.y})"` | `__str__` must **return** a string. Printing inside it returns `None`, so `print(p)` raises TypeError: __str__ returned non-string. |
:::fixed
```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

p = Point(3, 4)
print(p)
```
:::end

:::problem medium | Bank account withdraw | 2 errors
**Task:** Start with 1000, withdraw 300 and print the balance, 700.

```python bug
class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            balance -= amount

acc = Account(1000)
Account.withdraw(300)
print(acc.balance)
```

Expected output (after fixing):

```text
700
```
:::hint
There are **2** errors. Check lines 7, 10.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: Account.withdraw() missing 1 required positional argument: 'amount' (line 10)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 7 | `            balance -= amount` | `            self.balance -= amount` | Without `self.`, Python treats `balance` as a **local variable** that has no value yet (UnboundLocalError). |
| 10 | `Account.withdraw(300)` | `acc.withdraw(300)` | Calling the method on the **class** passes 300 as `self`, and `amount` is missing (TypeError). Call it on the object: `acc.withdraw(300)`. |
:::fixed
```python
class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

acc = Account(1000)
acc.withdraw(300)
print(acc.balance)
```
:::end

:::problem medium | Class attribute shared | 1 error
**Task:** Count how many objects were created: print 2.

```python bug
class Robot:
    count = 0

    def __init__(self):
        count += 1

Robot()
Robot()
print(Robot.count)
```

Expected output (after fixing):

```text
2
```
:::hint
There is **1** error. Check line 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`UnboundLocalError: cannot access local variable 'count' where it is not associated with a value (line 5)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 5 | `        count += 1` | `        Robot.count += 1` | `count` alone is an undefined **local** name inside the method (UnboundLocalError). The class attribute is `Robot.count`. |
:::fixed
```python
class Robot:
    count = 0

    def __init__(self):
        Robot.count += 1

Robot()
Robot()
print(Robot.count)
```
:::end

:::problem medium | Instance list, not class list | 1 error
**Task:** Each cart has its own items: print `['tea'] []`.

```python bug
class Cart:
    items = []

    def add(self, item):
        self.items.append(item)

a, b = Cart(), Cart()
a.add("tea")
print(a.items, b.items)
```

Expected output (after fixing):

```text
['tea'] []
```
:::hint
There is **1** error. Check line 2.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
['tea'] ['tea']
```

instead of

```text
['tea'] []
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 2 | `    items = []` | `    def __init__(self):`<br>`        self.items = []` | A list created at **class level** is shared by every cart, so `b` would also show `['tea']`. Create it in `__init__` as `self.items`. |
:::fixed
```python
class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

a, b = Cart(), Cart()
a.add("tea")
print(a.items, b.items)
```
:::end

:::problem medium | Inheritance and super | 2 errors
**Task:** A Student is a Person with an id: print `Ada 42`.

```python bug
class Person:
    def __init__(self, name):
        self.name = name

class Student:
    def __init__(self, name, sid):
        super.__init__(name)
        self.sid = sid

s = Student("Ada", 42)
print(s.name, s.sid)
```

Expected output (after fixing):

```text
Ada 42
```
:::hint
There are **2** errors. Check lines 5, 7.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: descriptor '__init__' requires a 'super' object but received a 'str' (line 7)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 5 | `class Student:` | `class Student(Person):` | Without `(Person)` there's **no inheritance**, so `super().__init__(name)` calls `object.__init__` with an extra argument (TypeError). |
| 7 | `        super.__init__(name)` | `        super().__init__(name)` | `super` must be **called**: `super().__init__(...)`. |
:::fixed
```python
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, sid):
        super().__init__(name)
        self.sid = sid

s = Student("Ada", 42)
print(s.name, s.sid)
```
:::end

:::problem medium | Comparing objects with __eq__ | 1 error
**Task:** Two points with the same coordinates should be equal: print `True`.

```python bug
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __equal__(self, other):
        return self.x == other.x and self.y == other.y

print(Point(1, 2) == Point(1, 2))
```

Expected output (after fixing):

```text
True
```
:::hint
There is **1** error. Check line 5.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
False
```

instead of

```text
True
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 5 | `    def __equal__(self, other):` | `    def __eq__(self, other):` | The special method for `==` is **`__eq__`**. `__equal__` is never called, so `==` compares identity and prints False. |
:::fixed
```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

print(Point(1, 2) == Point(1, 2))
```
:::end

:::problem hard | State class for a priority queue | 1 error
**Task:** Put two states in a PriorityQueue and get the one with the smaller f first: print `C`.

```python bug
from queue import PriorityQueue

class State:
    def __init__(self, nid, f):
        self.nid = nid
        self.f = f


q = PriorityQueue()
q.put(State("A", 7))
q.put(State("C", 4))
print(q.get().nid)
```

Expected output (after fixing):

```text
C
```
:::hint
There is **1** error. Check line missing (lines 8–9).
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: '<' not supported between instances of 'State' and 'State' (line 11)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| missing (lines 8–9) | *(nothing)* | `    def __lt__(self, other):`<br>`        return self.f < other.f` | Without **`__lt__`**, the queue can't compare two State objects (TypeError: '<' not supported between instances of 'State' and 'State'). Define `__lt__` to compare `f`. |
:::fixed
```python
from queue import PriorityQueue

class State:
    def __init__(self, nid, f):
        self.nid = nid
        self.f = f

    def __lt__(self, other):
        return self.f < other.f

q = PriorityQueue()
q.put(State("A", 7))
q.put(State("C", 4))
print(q.get().nid)
```
:::end

:::problem hard | Wrong direction in __lt__ | 1 error
**Task:** The smallest f should come out first: print `[4, 6, 7]`.

```python bug
import heapq

class State:
    def __init__(self, f):
        self.f = f

    def __lt__(self, other):
        return self.f > other.f

heap = []
for f in [7, 4, 6]:
    heapq.heappush(heap, State(f))
print([heapq.heappop(heap).f for _ in range(3)])
```

Expected output (after fixing):

```text
[4, 6, 7]
```
:::hint
There is **1** error. Check line 8.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

It runs, but prints the wrong thing:

```text
[7, 6, 4]
```

instead of

```text
[4, 6, 7]
```

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 8 | `        return self.f > other.f` | `        return self.f < other.f` | With `>`, the **largest** f counts as smallest, so the heap becomes a max-heap: `[7, 6, 4]`. A* needs `<`. |
:::fixed
```python
import heapq

class State:
    def __init__(self, f):
        self.f = f

    def __lt__(self, other):
        return self.f < other.f

heap = []
for f in [7, 4, 6]:
    heapq.heappush(heap, State(f))
print([heapq.heappop(heap).f for _ in range(3)])
```
:::end

:::problem hard | Method calling another method | 1 error
**Task:** `perimeter` should reuse `side`: print 12.

```python bug
class Square:
    def __init__(self, a):
        self.a = a

    def side(self):
        return self.a

    def perimeter(self):
        return 4 * side()

print(Square(3).perimeter())
```

Expected output (after fixing):

```text
12
```
:::hint
There is **1** error. Check line 9.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`NameError: name 'side' is not defined. Did you mean: 'self.side'? (line 9)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 9 | `        return 4 * side()` | `        return 4 * self.side()` | Methods are called through **`self.`**: `side()` alone is an undefined name (NameError). |
:::fixed
```python
class Square:
    def __init__(self, a):
        self.a = a

    def side(self):
        return self.a

    def perimeter(self):
        return 4 * self.side()

print(Square(3).perimeter())
```
:::end

:::problem hard | Static method | 2 errors
**Task:** Call a static helper **on an object** to print the distance between (0, 0) and (3, 4): 5.0.

```python bug

class Geo:
    def dist(p, q):
        return math.dist(p, q)

g = Geo()
print(g.dist((0, 0), (3, 4)))
```

Expected output (after fixing):

```text
5.0
```
:::hint
There are **2** errors. Check lines missing (line 1), missing (line 3).
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: Geo.dist() takes 2 positional arguments but 3 were given (line 7)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| missing (line 1) | *(nothing)* | `import math` | `math` is used but never imported (NameError). Add `import math`. |
| missing (line 3) | *(nothing)* | `    @staticmethod` | Without `@staticmethod`, calling it on an object passes the object as the first argument: `dist(g, (0,0), (3,4))`, which is 3 arguments for 2 parameters (TypeError). A static method gets **no `self`**. |
:::fixed
```python
import math

class Geo:
    @staticmethod
    def dist(p, q):
        return math.dist(p, q)

g = Geo()
print(g.dist((0, 0), (3, 4)))
```
:::end

:::problem hard | Counter with __str__ and __len__ | 1 error
**Task:** `print(len(t), t)` should print `2 Team(2 players)`.

```python bug
class Team:
    def __init__(self):
        self.players = []

    def add(self, name):
        self.players.append(name)

    def len(self):
        return len(self.players)

    def __str__(self):
        return f"Team({len(self)} players)"

t = Team()
t.add("Ada")
t.add("Bob")
print(len(t), t)
```

Expected output (after fixing):

```text
2 Team(2 players)
```
:::hint
There is **1** error. Check line 8.
:::errors
<p class="err-run"><b>If you run the buggy code:</b></p>

Python stops with **`TypeError: object of type 'Team' has no len() (line 17)`**. That's a **runtime** error: the lines before it did run.

| Line | Buggy | Fixed | Why |
|---|---|---|---|
| 8 | `    def len(self):` | `    def __len__(self):` | `len(t)` calls the special method **`__len__`**. A method named `len` isn't used by `len()` (TypeError: object of type 'Team' has no len()). |
:::fixed
```python
class Team:
    def __init__(self):
        self.players = []

    def add(self, name):
        self.players.append(name)

    def __len__(self):
        return len(self.players)

    def __str__(self):
        return f"Team({len(self)} players)"

t = Team()
t.add("Ada")
t.add("Bob")
print(len(t), t)
```
:::end
