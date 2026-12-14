SLUG = "prep-surprise-classes"
TITLE = "Classes & objects"
INTRO = "Write-the-class questions: attributes, methods, `__str__`, `__lt__`, class attributes, static and class methods."

PROGS = [
S("Rectangle", "basic", "Write `Rectangle(w, h)` with `area()`, `perimeter()` and `is_square()`.",
  """
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)

    def is_square(self):
        return self.w == self.h

print(Rectangle(4, 5).area(), Rectangle(4, 5).perimeter(), Rectangle(3, 3).is_square())   # 20 18 True
""", """
r = Rectangle(4, 5)
assert r.area() == 20 and r.perimeter() == 18 and r.is_square() is False
assert Rectangle(3, 3).is_square() is True
""", "Store the data on `self` in `__init__`, and every method reads it through `self.`."),

S("Bank account", "basic", "Write `Account(owner, balance=0)` with `deposit(x)` and `withdraw(x)` (which returns False, without changing anything, if there's not enough money).",
  """
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, x):
        self.balance += x

    def withdraw(self, x):
        if x > self.balance:
            return False
        self.balance -= x
        return True

a = Account("Ada", 100)
a.deposit(50)
print(a.withdraw(500), a.withdraw(30), a.balance)   # False True 120
""", """
a = Account("Ada", 100)
a.deposit(50)
assert a.withdraw(500) is False and a.balance == 150
assert a.withdraw(30) is True and a.balance == 120
assert Account("Bob").balance == 0
""", "Methods change the object's state through `self.balance`. Returning True/False lets the caller know whether it worked."),

S("Student with __str__", "basic", "Write `Student(name, marks)` with `average()` and `__str__` returning e.g. `Nadia: 85.0`.",
  """
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def __str__(self):
        return f"{self.name}: {self.average():.1f}"

print(Student("Nadia", [80, 90, 85]))   # Nadia: 85.0
""", """
s = Student("Nadia", [80, 90, 85])
assert s.average() == 85.0
assert str(s) == "Nadia: 85.0"
""", "`__str__` must **return** a string, and `print(obj)` calls it. Methods can call other methods via `self.`."),

S("Counter with a class attribute", "basic", "Write `Robot(name)`, where the class attribute `Robot.count` counts how many robots were created.",
  """
class Robot:
    count = 0

    def __init__(self, name):
        self.name = name
        Robot.count += 1

Robot("R1")
Robot("R2")
print(Robot.count)   # 2
""", """
Robot.count = 0
Robot("a"); Robot("b"); Robot("c")
assert Robot.count == 3
assert Robot("z").name == "z"
""", "A class attribute belongs to the class and is shared by every object. Update it through the class name: `Robot.count += 1`."),

S("Vector with operators", "medium", "Write `Vector(x, y)` supporting `+`, `==`, `abs()` (its length) and `__str__` → `Vector(1, 2)`.",
  """
import math

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

print(Vector(1, 2) + Vector(3, 4), abs(Vector(3, 4)))   # Vector(4, 6) 5.0
""", """
assert Vector(1, 2) + Vector(3, 4) == Vector(4, 6)
assert abs(Vector(3, 4)) == 5.0
assert str(Vector(1, 2)) == "Vector(1, 2)"
""", "Special (dunder) methods make operators work: `+` calls `__add__`, `==` calls `__eq__`, `abs()` calls `__abs__`."),

S("Inheritance: shapes", "medium", "Write a base class `Shape` with `area()` returning 0 and `describe()` returning `\"<ClassName> with area <area>\"`, and subclasses `Circle(r)` and `Square(a)` that override `area()`.",
  """
import math

class Shape:
    def area(self):
        return 0

    def describe(self):
        return f"{type(self).__name__} with area {self.area():.2f}"

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

class Square(Shape):
    def __init__(self, a):
        self.a = a

    def area(self):
        return self.a ** 2

print(Square(3).describe())   # Square with area 9.00
""", """
assert Square(3).describe() == "Square with area 9.00"
assert Circle(1).describe() == "Circle with area 3.14"
assert Shape().area() == 0
""", "`describe` lives once in the base class, but `self.area()` calls the **subclass's** version: that's polymorphism."),

S("State class for A*", "medium", "Write `State(nid, parent, g, f)` with `__lt__` (smaller f first; on a tie, larger g first) and a method `path()` returning the node ids from the start to this state.",
  """
class State:
    def __init__(self, nid, parent, g, f):
        self.nid = nid
        self.parent = parent
        self.g = g
        self.f = f

    def __lt__(self, other):
        if self.f != other.f:
            return self.f < other.f
        return self.g > other.g

    def path(self):
        out = []
        s = self
        while s is not None:
            out.append(s.nid)
            s = s.parent
        return out[::-1]

s = State("S", None, 0, 5)
a = State("A", s, 2, 6)
print(a.path(), a < State("B", s, 1, 7))   # ['S', 'A'] True
""", """
s = State("S", None, 0, 5); a = State("A", s, 2, 6); g = State("G", a, 4, 6)
assert g.path() == ["S", "A", "G"]
assert a < State("B", s, 1, 7) and not (State("B", s, 1, 7) < a)
assert g < State("C", s, 3, 6)
from queue import PriorityQueue
q = PriorityQueue(); q.put(State("X", None, 0, 9)); q.put(State("Y", None, 0, 2))
assert q.get().nid == "Y"
""", "`__lt__` is what `PriorityQueue`/`heapq` use to order states. `path()` follows the parent links back, then reverses."),

S("Stack class", "medium", "Write `Stack` with `push(x)`, `pop()` (None if empty), `peek()`, `is_empty()` and `__len__`.",
  """
class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        return self.items.pop() if self.items else None

    def peek(self):
        return self.items[-1] if self.items else None

    def is_empty(self):
        return len(self.items) == 0

    def __len__(self):
        return len(self.items)

s = Stack()
s.push(1)
s.push(2)
print(s.pop(), len(s), s.peek())   # 2 1 1
""", """
s = Stack()
assert s.is_empty() and s.pop() is None and s.peek() is None
s.push(1); s.push(2)
assert len(s) == 2 and s.pop() == 2 and s.peek() == 1 and not s.is_empty()
""", "A list's end is the top of the stack, and `append`/`pop()` are O(1) there. Creating the list in `__init__` gives each stack its own list."),

S("Class method constructor", "hard", "Write `Temperature(celsius)` with a classmethod `from_fahrenheit(f)` and a staticmethod `c_to_f(c)`.",
  """
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        return cls((f - 32) * 5 / 9)

    @staticmethod
    def c_to_f(c):
        return c * 9 / 5 + 32

print(Temperature.from_fahrenheit(212).celsius, Temperature.c_to_f(100))   # 100.0 212.0
""", """
assert Temperature.from_fahrenheit(212).celsius == 100.0
assert Temperature.c_to_f(100) == 212.0
assert isinstance(Temperature.from_fahrenheit(32), Temperature)
""", "A **classmethod** gets the class as `cls` and is used as an alternative constructor. A **staticmethod** gets no `self`/`cls` and is just a helper function stored in the class."),

S("Library system", "hard", "Write `Book(title)` and `Library` with `add(book)`, `borrow(title)` (False if missing or already borrowed) and `available()` (sorted titles not borrowed).",
  """
class Book:
    def __init__(self, title):
        self.title = title
        self.borrowed = False

class Library:
    def __init__(self):
        self.books = {}

    def add(self, book):
        self.books[book.title] = book

    def borrow(self, title):
        book = self.books.get(title)
        if book is None or book.borrowed:
            return False
        book.borrowed = True
        return True

    def available(self):
        return sorted(t for t, b in self.books.items() if not b.borrowed)

lib = Library()
lib.add(Book("Python"))
lib.add(Book("AI"))
print(lib.borrow("AI"), lib.borrow("AI"), lib.available())   # True False ['Python']
""", """
lib = Library(); lib.add(Book("Python")); lib.add(Book("AI"))
assert lib.borrow("AI") is True and lib.borrow("AI") is False and lib.borrow("Math") is False
assert lib.available() == ["Python"]
assert Library().available() == []
""", "Objects working together: the Library stores Book objects in a dict and changes their state. `dict.get` returns None for a missing title."),
]
