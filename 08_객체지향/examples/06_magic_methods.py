# 매직 메서드 — 연산자 오버로딩 종합
# 실행: python 06_magic_methods.py

print("=" * 60)
print("1. Vector 클래스 — 연산자 오버로딩 종합")
print("=" * 60)

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # 표현
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

    # 산술 연산
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):                    # v * 3
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):                   # 3 * v (역방향)
        return self.__mul__(scalar)

    def __neg__(self):                            # -v
        return Vector(-self.x, -self.y)

    # 비교
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

    # 길이 / 인덱싱
    def __len__(self):
        return 2

    def __getitem__(self, i):
        return (self.x, self.y)[i]

    # 진위
    def __bool__(self):
        return self.x != 0 or self.y != 0

    # 절댓값 (길이)
    def __abs__(self):
        return (self.x**2 + self.y**2) ** 0.5


v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"  v1 = {v1}    (str)")
print(f"  repr(v1)     = {repr(v1)}")
print(f"  v1 + v2      = {v1 + v2}")
print(f"  v1 - v2      = {v1 - v2}")
print(f"  v1 * 3       = {v1 * 3}")
print(f"  3 * v1       = {3 * v1}    (__rmul__)")
print(f"  -v1          = {-v1}")
print(f"  v1 == Vector(3, 4) = {v1 == Vector(3, 4)}")
print(f"  v1 == v2     = {v1 == v2}")
print(f"  len(v1)      = {len(v1)}")
print(f"  v1[0], v1[1] = {v1[0]}, {v1[1]}")
print(f"  bool(v1)     = {bool(v1)}")
print(f"  bool(Vector(0, 0)) = {bool(Vector(0, 0))}")
print(f"  abs(v1)      = {abs(v1)}")

# __hash__ 정의했으니 set/dict에 OK
s = {Vector(1, 2), Vector(3, 4), Vector(1, 2)}
print(f"  set 크기: {len(s)}    (중복 제거)")


print()
print("=" * 60)
print("2. __str__ vs __repr__")
print("=" * 60)

class Date:
    def __init__(self, y, m, d):
        self.y, self.m, self.d = y, m, d

    def __repr__(self):
        return f"Date({self.y}, {self.m}, {self.d})"     # 정확한 표현

    def __str__(self):
        return f"{self.y:04d}-{self.m:02d}-{self.d:02d}"  # 사람 친화

date = Date(2026, 5, 11)
print(f"  print(date)  → {date}")          # __str__
print(f"  repr(date)   → {repr(date)}")     # __repr__
print(f"  [date]       → {[date]}")         # 컬렉션은 항상 repr


print()
print("=" * 60)
print("3. __call__ — 인스턴스를 함수처럼")
print("=" * 60)

class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, x):                  # 인스턴스를 ()로 부를 수 있게
        return x * self.factor

double = Multiplier(2)
triple = Multiplier(3)

print(f"  double(5) = {double(5)}        ← 인스턴스가 함수처럼")
print(f"  triple(7) = {triple(7)}")
print(f"  callable(double) = {callable(double)}")


print()
print("=" * 60)
print("4. __contains__ — in 연산자")
print("=" * 60)

class Bag:
    def __init__(self, items):
        self.items = list(items)

    def __contains__(self, item):
        return item in self.items

b = Bag(["사과", "바나나", "체리"])
print(f"  '사과' in b   = {'사과' in b}")
print(f"  '망고' in b   = {'망고' in b}")


print()
print("=" * 60)
print("5. __getitem__, __setitem__ — 인덱싱")
print("=" * 60)

class Inventory:
    def __init__(self):
        self.items = {}

    def __getitem__(self, key):
        return self.items[key]

    def __setitem__(self, key, value):
        self.items[key] = value

    def __delitem__(self, key):
        del self.items[key]

inv = Inventory()
inv["검"] = 5
inv["방패"] = 3
print(f"  inv['검']  = {inv['검']}")
print(f"  inv['방패'] = {inv['방패']}")
del inv["검"]
print(f"  del inv['검'] 후: {inv.items}")


print()
print("=" * 60)
print("6. __iter__ — for 루프 지원 (챕터 11에서 자세히)")
print("=" * 60)

class CountDown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        n = self.start
        while n > 0:
            yield n
            n -= 1

for x in CountDown(5):
    print(f"  {x}")


print()
print("=" * 60)
print("7. 정리표 — 자주 쓰는 매직 메서드")
print("=" * 60)

print("""
표현:     __repr__, __str__, __format__
비교:     __eq__, __ne__, __lt__, __le__, __gt__, __ge__
해시:     __hash__       (immutable 객체에 정의)
산술:     __add__, __sub__, __mul__, __truediv__, __floordiv__, __mod__, __pow__
역산술:   __radd__, __rsub__, ...    (3 + v 같은 경우)
누적:     __iadd__, __isub__, ...    (+=, -=)
단항:     __neg__, __pos__, __abs__
변환:     __int__, __float__, __bool__, __str__
컨테이너: __len__, __getitem__, __setitem__, __delitem__, __contains__
이터레이터: __iter__, __next__
호출:     __call__
컨텍스트: __enter__, __exit__     (with 문)
""")
