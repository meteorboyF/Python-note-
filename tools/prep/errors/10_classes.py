SLUG = "prep-errors-classes"
TITLE = "Classes & objects"
INTRO = """
Errors in this topic: a **missing `self`** parameter, forgetting `self.` on attributes, `__init__` spelled wrong (`_init_`, `__int__`), calling a method without `()`, **class vs instance attributes**, `__str__` that prints instead of returning, and `__lt__` for sorting / priority queues (the A* `State` class!).
"""

PROBLEMS = [
P("Missing self", "basic",
  "Create a dog and print `Rex says woof`.",
  """
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return self.name + " says woof"

d = Dog("Rex")
print(d.bark())
""",
  [(5, "    def bark():", "Every instance method needs **`self`** as its first parameter: `d.bark()` passes the object automatically (TypeError: takes 0 positional arguments but 1 was given)."),]),

P("Attribute without self", "basic",
  "Print the rectangle's area, 12.",
  """
class Rect:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

print(Rect(3, 4).area())
""",
  [(3, "        w = w", "Without `self.`, `w = w` only makes a **local variable** that vanishes after `__init__`. The object never gets a `w` (AttributeError later)."),
   (7, "        return w * h", "Inside a method, attributes must be read through `self.` (NameError: name 'w' is not defined).")]),

P("Constructor name", "basic",
  "Create a student and print `Nadia`.",
  """
class Student:
    def __init__(self, name):
        self.name = name

s = Student("Nadia")
print(s.name)
""",
  [(2, "    def _init_(self, name):", "The constructor is **`__init__`** with **two** underscores on each side. `_init_` is just an ordinary method, so `Student(\"Nadia\")` gets an unexpected argument (TypeError).")]),

P("Calling a method", "basic",
  "Print the circle's area rounded to 2 decimals: 12.57.",
  """
import math

class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

c = Circle(2)
print(round(c.area(), 2))
""",
  [(11, "print(round(c.area, 2))", "Without `()` you get the **method object**, not its result (TypeError: type method doesn't define __round__).")]),

P("__str__ must return", "basic",
  "`print(p)` should show `Point(3, 4)`.",
  """
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

p = Point(3, 4)
print(p)
""",
  [(7, '        print(f"Point({self.x}, {self.y})")', "`__str__` must **return** a string. Printing inside it returns `None`, so `print(p)` raises TypeError: __str__ returned non-string.")]),

P("Bank account withdraw", "medium",
  "Start with 1000, withdraw 300 and print the balance, 700.",
  """
class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

acc = Account(1000)
acc.withdraw(300)
print(acc.balance)
""",
  [(7, "            balance -= amount", "Without `self.`, Python treats `balance` as a **local variable** that has no value yet (UnboundLocalError)."),
   (10, "Account.withdraw(300)", "Calling the method on the **class** passes 300 as `self`, and `amount` is missing (TypeError). Call it on the object: `acc.withdraw(300)`.")]),

P("Class attribute shared", "medium",
  "Count how many objects were created: print 2.",
  """
class Robot:
    count = 0

    def __init__(self):
        Robot.count += 1

Robot()
Robot()
print(Robot.count)
""",
  [(5, "        count += 1", "`count` alone is an undefined **local** name inside the method (UnboundLocalError). The class attribute is `Robot.count`.")]),

P("Instance list, not class list", "medium",
  "Each cart has its own items: print `['tea'] []`.",
  """
class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

a, b = Cart(), Cart()
a.add("tea")
print(a.items, b.items)
""",
  [((2, 3), "    items = []", "A list created at **class level** is shared by every cart, so `b` would also show `['tea']`. Create it in `__init__` as `self.items`.")]),

P("Inheritance and super", "medium",
  "A Student is a Person with an id: print `Ada 42`.",
  """
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, sid):
        super().__init__(name)
        self.sid = sid

s = Student("Ada", 42)
print(s.name, s.sid)
""",
  [(5, "class Student:", "Without `(Person)` there's **no inheritance**, so `super().__init__(name)` calls `object.__init__` with an extra argument (TypeError)."),
   (7, "        super.__init__(name)", "`super` must be **called**: `super().__init__(...)`.")]),

P("Comparing objects with __eq__", "medium",
  "Two points with the same coordinates should be equal: print `True`.",
  """
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

print(Point(1, 2) == Point(1, 2))
""",
  [(5, "    def __equal__(self, other):", "The special method for `==` is **`__eq__`**. `__equal__` is never called, so `==` compares identity and prints False.")]),

P("State class for a priority queue", "hard",
  "Put two states in a PriorityQueue and get the one with the smaller f first: print `C`.",
  """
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
""",
  [((8, 9), "", "Without **`__lt__`**, the queue can't compare two State objects (TypeError: '<' not supported between instances of 'State' and 'State'). Define `__lt__` to compare `f`.")]),

P("Wrong direction in __lt__", "hard",
  "The smallest f should come out first: print `[4, 6, 7]`.",
  """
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
""",
  [(8, "        return self.f > other.f", "With `>`, the **largest** f counts as smallest, so the heap becomes a max-heap: `[7, 6, 4]`. A* needs `<`.")]),

P("Method calling another method", "hard",
  "`perimeter` should reuse `side`: print 12.",
  """
class Square:
    def __init__(self, a):
        self.a = a

    def side(self):
        return self.a

    def perimeter(self):
        return 4 * self.side()

print(Square(3).perimeter())
""",
  [(9, "        return 4 * side()", "Methods are called through **`self.`**: `side()` alone is an undefined name (NameError).")]),

P("Static method", "hard",
  "Call a static helper **on an object** to print the distance between (0, 0) and (3, 4): 5.0.",
  """
import math

class Geo:
    @staticmethod
    def dist(p, q):
        return math.dist(p, q)

g = Geo()
print(g.dist((0, 0), (3, 4)))
""",
  [(1, "", "`math` is used but never imported (NameError). Add `import math`."),
   (4, "", "Without `@staticmethod`, calling it on an object passes the object as the first argument: `dist(g, (0,0), (3,4))`, which is 3 arguments for 2 parameters (TypeError). A static method gets **no `self`**.")]),

P("Counter with __str__ and __len__", "hard",
  "`print(len(t), t)` should print `2 Team(2 players)`.",
  """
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
""",
  [(8, "    def len(self):", "`len(t)` calls the special method **`__len__`**. A method named `len` isn't used by `len()` (TypeError: object of type 'Team' has no len())."),]),
]
