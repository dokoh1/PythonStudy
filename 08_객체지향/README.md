# 08. 객체지향 (OOP)

## 🎯 이 챕터에서 배우는 것
- `class`, `__init__`, **`self`** — 가장 충격적인 부분
- 인스턴스 변수 vs 클래스 변수
- 인스턴스/클래스/정적 메서드 (`@classmethod`, `@staticmethod`)
- 상속, `super()`, 다중 상속, **MRO** (Method Resolution Order)
- ⭐ **매직 메서드** — `__str__`, `__eq__`, `__add__`, `__len__` 등 (연산자 오버로딩)
- `@property` — getter/setter
- 비공개 관례 — `_var`, `__var` (네임 맹글링)
- `@dataclass` — 보일러플레이트 자동 생성 (3.7+)
- 추상 클래스 (`abc`)

---

## 1. 가장 단순한 클래스

```python
class Dog:
    def __init__(self, name, age):       # 생성자
        self.name = name                  # 인스턴스 변수
        self.age = age

    def bark(self):                       # 인스턴스 메서드
        print(f"{self.name}: 멍멍!")

d = Dog("뽀삐", 3)                       # 인스턴스 생성 (new 키워드 없음)
d.bark()                                  # 뽀삐: 멍멍!
print(d.name)                             # 뽀삐
```

### C/C++/C#과 가장 충격적인 차이

| | C++/C# | **Python** |
|---|---|---|
| 인스턴스 생성 | `new Dog(...)` | **`Dog(...)`** (new 없음) |
| 생성자 이름 | 클래스명 / `Dog()` | **`__init__`** |
| 인스턴스 참조 | `this` (암묵적) | **`self` (명시적, 첫 인자)** |
| private/public | 키워드 | **관례** (`_var`, `__var`) |
| 멤버 선언 | 별도 필드 선언 | `__init__` 안에서 `self.x = ...` |

### `self` 가 왜 필요한가?

```python
class Dog:
    def bark(self):                # self 명시
        print(f"{self.name}: 멍멍")

d.bark()                            # Python이 자동으로 d를 self로 넘김
# = Dog.bark(d) 와 동등
```

C++의 `this`는 컴파일러가 숨겨주는데, Python은 **명시적**으로 첫 인자로 받음. Python의 철학: "Explicit is better than implicit."

---

## 2. 인스턴스 변수 vs 클래스 변수

```python
class Dog:
    species = "Canis familiaris"     # 클래스 변수 — 모든 인스턴스 공유

    def __init__(self, name):
        self.name = name              # 인스턴스 변수 — 각자 따로

d1 = Dog("뽀삐")
d2 = Dog("초코")

d1.species          # 'Canis familiaris' (클래스 공유)
d2.species          # 'Canis familiaris'
d1.name             # '뽀삐' (개별)
d2.name             # '초코'

Dog.species = "Canis"   # 클래스 변수 수정 → 모든 인스턴스에 영향
```

### ⚠️ 함정 — Mutable 클래스 변수

```python
class Dog:
    tricks = []                       # ❌ 모든 인스턴스가 공유

    def add_trick(self, trick):
        self.tricks.append(trick)

d1, d2 = Dog(), Dog()
d1.add_trick("앉아")
print(d2.tricks)                      # ['앉아']    !! d2도 변함

# 해결 — __init__ 안에서
class Dog:
    def __init__(self):
        self.tricks = []              # 각 인스턴스마다 새 리스트
```

이건 챕터 5의 **mutable default argument 함정**과 같은 원리.

---

## 3. 메서드 3종 — 인스턴스 / 클래스 / 정적

```python
class Calc:
    PI = 3.14159

    def __init__(self, value):
        self.value = value

    # 1. 인스턴스 메서드 — 첫 인자 self
    def double(self):
        return self.value * 2

    # 2. 클래스 메서드 — 첫 인자 cls (클래스 자체)
    @classmethod
    def from_string(cls, s):
        return cls(int(s))             # cls = 이 클래스. 자식 클래스면 자식이 됨

    # 3. 정적 메서드 — 클래스나 인스턴스 무관
    @staticmethod
    def add(a, b):
        return a + b

c = Calc(5)
c.double()                              # 10 — 인스턴스로 호출
Calc.from_string("42")                  # Calc(42) — 클래스로 호출
Calc.add(3, 4)                          # 7 — 둘 다 무관
```

**언제 뭘 쓰나?**
- 인스턴스 메서드 — 인스턴스 상태에 접근 (가장 흔함)
- `@classmethod` — **대안 생성자** (`from_string`, `from_dict` 등)
- `@staticmethod` — 유틸 함수인데 클래스에 그루핑하고 싶을 때

---

## 4. 상속

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name}: 소리")


class Dog(Animal):                      # 상속
    def __init__(self, name, breed):
        super().__init__(name)          # 부모 __init__ 호출
        self.breed = breed

    def speak(self):                    # 오버라이드
        print(f"{self.name}({self.breed}): 멍멍")

d = Dog("뽀삐", "푸들")
d.speak()                                # 뽀삐(푸들): 멍멍
isinstance(d, Dog)                       # True
isinstance(d, Animal)                    # True (자식도 부모 타입)
```

### `super()`
- 부모 클래스를 가리키는 객체
- 부모의 메서드 호출에 사용

### 모든 클래스는 결국 `object`를 상속

```python
class Foo:        # = class Foo(object): 와 동등
    pass
```

`object` 가 모든 매직 메서드의 기본 구현을 제공.

---

## 5. 다중 상속과 MRO

```python
class A:
    def hello(self): print("A")

class B(A):
    def hello(self): print("B")

class C(A):
    def hello(self): print("C")

class D(B, C):                          # 다중 상속!
    pass

d = D()
d.hello()                                # ?
```

**누구의 hello가 호출될까?** → **MRO (Method Resolution Order)** 가 결정.

```python
D.__mro__
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)
```

→ D → B → C → A → object 순으로 찾음. **B의 hello가 호출됨.**

Python은 **C3 선형화 알고리즘**을 사용. 다이아몬드 상속(A를 B, C가 상속하고 D가 둘 다 상속)도 합리적으로 처리.

> **C# 비교**: 클래스는 단일 상속만 (인터페이스 다중 구현). 다중 상속 함정 회피.
> **C++ 비교**: 다중 상속 가능. virtual 키워드로 다이아몬드 문제 해결.

### Mixin 패턴 — 다중 상속의 실용적 활용

```python
class LoggerMixin:
    def log(self, msg):
        print(f"[LOG] {msg}")

class SerializerMixin:
    def to_json(self):
        import json
        return json.dumps(self.__dict__)

class User(LoggerMixin, SerializerMixin):
    def __init__(self, name):
        self.name = name

u = User("Bob")
u.log("created")                         # [LOG] created
u.to_json()                              # '{"name": "Bob"}'
```

여러 클래스에서 기능을 조립.

---

## 6. ⭐ 매직 메서드 — 연산자 오버로딩

`__xxx__` 형태의 메서드. 챕터 1에서 만난 `__add__`, `__bool__`, `__len__` 의 정체.

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):                  # repr(v) 출력 형식
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):            # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):             # v1 == v2
        return self.x == other.x and self.y == other.y

    def __abs__(self):                   # abs(v)
        return (self.x**2 + self.y**2) ** 0.5

    def __len__(self):                   # len(v)
        return 2                          # 좌표 2개

    def __bool__(self):                  # if v:
        return self.x != 0 or self.y != 0

    def __getitem__(self, i):            # v[i]
        return (self.x, self.y)[i]


v1 = Vector(3, 4)
v2 = Vector(1, 2)
print(v1 + v2)         # Vector(4, 6)
print(v1 == Vector(3, 4))   # True
print(abs(v1))         # 5.0
print(len(v1))         # 2
print(v1[0])           # 3
```

### 주요 매직 메서드 카탈로그

| 매직 메서드 | 용도 |
|---|---|
| `__init__` | 생성자 |
| `__del__` | 소멸자 (드물게 씀) |
| `__str__` | `str(x)`, `print(x)` |
| `__repr__` | `repr(x)`, 디버그 |
| `__eq__`, `__lt__`, `__le__`, ... | `==`, `<`, `<=`, ... |
| `__hash__` | dict 키, set 멤버 |
| `__add__`, `__sub__`, `__mul__`, ... | `+`, `-`, `*`, ... |
| `__iadd__`, `__isub__`, ... | `+=`, `-=`, ... |
| `__len__` | `len(x)` |
| `__getitem__`, `__setitem__` | `x[i]`, `x[i] = v` |
| `__contains__` | `v in x` |
| `__iter__`, `__next__` | for 루프 (챕터 11) |
| `__call__` | `x()` (인스턴스를 함수처럼) |
| `__enter__`, `__exit__` | `with` (챕터 14) |
| `__bool__` | `bool(x)`, `if x:` |

### `__str__` vs `__repr__`
```python
class P:
    def __init__(self, x):
        self.x = x
    def __repr__(self):
        return f"P({self.x!r})"           # 정확한 표현 (재현 가능)
    def __str__(self):
        return f"point at {self.x}"       # 사람 친화적

p = P(5)
print(p)         # 'point at 5'        ← __str__
print([p])       # [P(5)]              ← __repr__ (컬렉션은 항상 repr 사용)
repr(p)          # 'P(5)'
```

> 💡 둘 중 하나만 정의할 거면 **`__repr__`**. (`__str__` 없으면 `__repr__` 사용함)

---

## 7. `@property` — 속성 같은 메서드

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):                    # getter — 그냥 c.radius 로 호출
        return self._radius

    @radius.setter
    def radius(self, value):             # setter — c.radius = 5 로 호출
        if value < 0:
            raise ValueError("음수 안 됨")
        self._radius = value

    @property
    def area(self):                      # 계산된 속성 (캐싱 없음)
        return 3.14159 * self._radius ** 2


c = Circle(5)
print(c.radius)         # 5     (메서드처럼 () 없음!)
print(c.area)           # 78.5

c.radius = 10           # setter 호출
# c.radius = -1         # ValueError
```

**C#의 `public int Radius { get; set; }`** 와 같은 위치.

### 왜 그냥 `c.radius = -1` 못 막나?
Python엔 `private` 키워드 없음. **`@property` 가 검증·계산을 끼워넣는 방법**.

---

## 8. 비공개 관례 — `_` 와 `__`

```python
class Foo:
    def __init__(self):
        self.public = 1              # 공개
        self._protected = 2          # 관례상 비공개 ("건드리지 마세요")
        self.__private = 3           # 이름 맹글링: _Foo__private 으로 바뀜

f = Foo()
print(f.public)         # 1
print(f._protected)     # 2 — 접근은 됨! 그러나 약속상 외부에서 안 씀
# print(f.__private)    # AttributeError — 이름이 바뀜
print(f._Foo__private)  # 3 — 실제론 이렇게 저장됨
```

### `_` 한 개
- **관례**: "외부에서 쓰지 마"
- 강제력 없음, 그냥 약속
- `from module import *` 때 제외됨

### `__` 두 개 (앞)
- **이름 맹글링** — `_클래스명__변수` 로 자동 변환
- 자식 클래스에서 실수로 같은 이름 만들지 않게 (충돌 방지)
- 진짜 private은 아님 — `obj._Foo__private` 으로 접근 가능

> **C++/C# 비교**: `private`은 컴파일 시점에 강제. Python은 **신뢰 기반**.

---

## 9. `@dataclass` — 보일러플레이트 자동 (3.7+)

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float = 0.0                       # 기본값

# 위 코드만으로 자동 생성됨:
#   __init__(self, x, y=0.0)
#   __repr__
#   __eq__

p1 = Point(3, 4)
p2 = Point(3, 4)
print(p1)               # Point(x=3, y=4)
print(p1 == p2)         # True
```

수동으로 짜면:
```python
class Point:
    def __init__(self, x, y=0.0):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"
    def __eq__(self, other):
        return isinstance(other, Point) and self.x == other.x and self.y == other.y
```

`@dataclass`가 한 줄로 다 만들어줌. **C#의 `record`** 와 같은 위치.

### 옵션
```python
@dataclass(frozen=True)        # 불변 (수정 시 에러)
@dataclass(order=True)         # __lt__, __le__ 등 비교 메서드 추가
@dataclass(slots=True)         # __slots__ 자동 (메모리 절약)
```

---

## 10. 추상 클래스 — `abc` 모듈

```python
from abc import ABC, abstractmethod

class Shape(ABC):                        # 추상 클래스
    @abstractmethod
    def area(self):                      # 자식이 반드시 구현해야 함
        pass

    def describe(self):                  # 일반 메서드도 OK
        return f"{type(self).__name__} (area={self.area()})"


class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r ** 2


# Shape()           # ❌ 추상 클래스는 인스턴스 못 만듦
c = Circle(5)
print(c.describe())  # Circle (area=78.5)
```

**C#/Java의 `abstract`** 와 같은 위치.

---

## 11. C/C++/C# 사용자가 자주 헷갈리는 포인트

| 헷갈림 | 진실 |
|---|---|
| `new Dog()` | ❌ `Dog()` |
| 생성자 이름 | ❌ `__init__` |
| `this` | ❌ `self` (명시적, 첫 인자) |
| `private` 키워드 | ❌ 관례 (`_`, `__`) |
| 멤버 변수 별도 선언 | ❌ `self.x = ...` 로 할당 시점에 생성 |
| 함수 오버로딩 (같은 이름 여러 시그니처) | ❌ 없음. 마지막 정의가 덮어씀. 기본값/`*args` 활용 |
| `static` 변수 | ❌ 클래스 변수로 |
| 다중 상속 | ✅ 가능 (C#은 인터페이스만, C++은 가능) |
| 추상 클래스 | `abc.ABC` + `@abstractmethod` |
| interface | 별도 키워드 없음. 추상 클래스 또는 `Protocol` (챕터 15) |
| 메서드 첫 인자 `self` 빠뜨림 | `TypeError: ... missing 1 required positional argument` |

---

## 12. 실습 — `examples/`

| 파일 | 내용 |
|---|---|
| `01_basic_class.py` | class, __init__, self, 인스턴스 생성 |
| `02_attributes.py` | 인스턴스 vs 클래스 변수 + mutable 함정 |
| `03_methods.py` | instance/class/static 메서드, 대안 생성자 |
| `04_inheritance.py` | 단일 상속, super, override |
| `05_multiple_inheritance.py` | 다중 상속, MRO, Mixin |
| `06_magic_methods.py` | Vector 클래스로 연산자 오버로딩 종합 |
| `07_property.py` | @property, getter/setter, 계산된 속성 |
| `08_dataclass.py` | @dataclass + 옵션들 |
| `09_abc.py` | 추상 클래스, Shape 계층 |

---

## ✅ 챕터 끝낼 즈음 답할 수 있어야 함

1. `Dog()` 와 `new Dog()` 의 차이?
2. 메서드 첫 인자 `self` 의 의미는?
3. 클래스 변수와 인스턴스 변수의 차이?
4. `@classmethod` 와 `@staticmethod` 의 차이?
5. `super().__init__()` 이 하는 일?
6. `D(B, C)` 의 MRO는 어떻게 결정되나?
7. `__str__` 과 `__repr__` 의 차이?
8. `_x`, `__x` 의 의미 차이?
9. `@dataclass` 가 자동으로 만들어주는 메서드들은?
10. 추상 클래스를 인스턴스화하면?

---

## 다음 챕터

→ **09. 예외 처리** — try/except, 커스텀 예외, raise from
