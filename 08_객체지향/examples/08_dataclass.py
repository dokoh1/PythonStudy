# @dataclass — 보일러플레이트 자동 (3.7+)
# 실행: python 08_dataclass.py

from dataclasses import dataclass, field
from typing import List

print("=" * 60)
print("1. 가장 단순한 dataclass")
print("=" * 60)

@dataclass
class Point:
    x: float
    y: float = 0.0                  # 기본값

# 위 코드만으로 자동 생성:
#   __init__(self, x, y=0.0)
#   __repr__
#   __eq__

p1 = Point(3, 4)
p2 = Point(3, 4)
p3 = Point(5)                       # y 기본값

print(f"  p1 = {p1}")               # Point(x=3, y=4)
print(f"  p3 = {p3}")               # Point(x=5, y=0.0)
print(f"  p1 == p2 = {p1 == p2}")   # True (자동 __eq__)
print(f"  p1 == p3 = {p1 == p3}")


print()
print("=" * 60)
print("2. 손으로 짜면 이만큼 됨 — 비교")
print("=" * 60)

class PointManual:
    def __init__(self, x, y=0.0):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"PointManual(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if not isinstance(other, PointManual):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

# 9줄 → @dataclass 한 줄이면 끝


print()
print("=" * 60)
print("3. frozen=True — 불변 객체")
print("=" * 60)

@dataclass(frozen=True)
class ImmutablePoint:
    x: float
    y: float

ip = ImmutablePoint(1, 2)
print(f"  ip = {ip}")

try:
    ip.x = 10                       # 수정 시도 — FrozenInstanceError
except Exception as e:
    print(f"  ip.x = 10 → {type(e).__name__}: {e}")

# frozen=True → __hash__ 자동 생성 → dict 키 / set 멤버 가능
s = {ImmutablePoint(0, 0), ImmutablePoint(1, 1), ImmutablePoint(0, 0)}
print(f"  set 크기: {len(s)}    (중복 제거)")


print()
print("=" * 60)
print("4. order=True — 비교 연산자 자동")
print("=" * 60)

@dataclass(order=True)
class Score:
    points: int
    name: str

scores = [Score(80, "Bob"), Score(95, "Alice"), Score(75, "Charlie")]
sorted_scores = sorted(scores)               # __lt__ 자동 생성
print(f"  정렬 결과:")
for s in sorted_scores:
    print(f"    {s}")

# points 우선, 같으면 name 으로 비교 (필드 순서대로)


print()
print("=" * 60)
print("5. ⚠️ mutable 기본값 — field(default_factory=...)")
print("=" * 60)

# ❌ 이렇게 하면 에러! (mutable default 함정)
# @dataclass
# class Container:
#     items: list = []          # ValueError!

# ✅ default_factory 사용
@dataclass
class Container:
    name: str
    items: List[str] = field(default_factory=list)        # 매번 새 리스트

c1 = Container("A")
c2 = Container("B")
c1.items.append("apple")
print(f"  c1 = {c1}")
print(f"  c2 = {c2}    (영향 안 받음)")


print()
print("=" * 60)
print("6. 메서드 추가 — 일반 클래스처럼")
print("=" * 60)

@dataclass
class Rectangle:
    width: float
    height: float

    def area(self):
        return self.width * self.height

    def __post_init__(self):                  # __init__ 끝나고 호출됨
        if self.width <= 0 or self.height <= 0:
            raise ValueError("크기는 양수여야 함")

r = Rectangle(3, 4)
print(f"  r = {r}")
print(f"  r.area() = {r.area()}")

try:
    Rectangle(-1, 5)
except ValueError as e:
    print(f"  Rectangle(-1, 5) → ValueError: {e}")


print()
print("=" * 60)
print("7. asdict / astuple — 변환")
print("=" * 60)

from dataclasses import asdict, astuple

p = Point(3, 4)
print(f"  asdict(p)  = {asdict(p)}")
print(f"  astuple(p) = {astuple(p)}")


print()
print("=" * 60)
print("8. C# record 비교")
print("=" * 60)

print("""
C# 9.0+:
  public record Point(double X, double Y);
  // 자동: 생성자, ToString, Equality, with 패턴 등

Python:
  @dataclass
  class Point:
      x: float
      y: float

→ 위치/철학 동일. 둘 다 "값 객체 빠르게 만들기" 도구.
""")
