# 추상 클래스 (abc 모듈) — Shape 계층
# 실행: python 09_abc.py

from abc import ABC, abstractmethod
import math

print("=" * 60)
print("1. 추상 클래스 정의")
print("=" * 60)

class Shape(ABC):                       # ABC 상속
    """모든 도형의 추상 기반 클래스."""

    @abstractmethod
    def area(self):                     # 자식 반드시 구현
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):                 # 일반 메서드도 가능
        return (f"{type(self).__name__}: "
                f"area={self.area():.2f}, perimeter={self.perimeter():.2f}")


print()
print("=" * 60)
print("2. 추상 클래스는 인스턴스 못 만듦")
print("=" * 60)

try:
    Shape()                              # ❌
except TypeError as e:
    print(f"  Shape() → TypeError: {e}")


print()
print("=" * 60)
print("3. 구체 클래스 — 모든 추상 메서드 구현")
print("=" * 60)

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def perimeter(self):
        return 2 * math.pi * self.r


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)


class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def area(self):
        # 헤론의 공식
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


shapes = [Circle(5), Rectangle(3, 4), Triangle(3, 4, 5)]
for s in shapes:
    print(f"  {s.describe()}")


print()
print("=" * 60)
print("4. ⚠️ 추상 메서드 일부만 구현 → 인스턴스 못 만듦")
print("=" * 60)

class IncompleteShape(Shape):
    def area(self):
        return 0
    # perimeter() 구현 안 함

try:
    IncompleteShape()
except TypeError as e:
    print(f"  IncompleteShape() → TypeError: {e}")


print()
print("=" * 60)
print("5. 추상 클래스 + 일반 메서드 활용 (Template Method)")
print("=" * 60)

class DataProcessor(ABC):
    """파이프라인 골격은 부모, 각 단계는 자식이 구현."""

    def run(self):                       # Template Method
        data = self.load()
        cleaned = self.clean(data)
        result = self.process(cleaned)
        self.save(result)
        return result

    @abstractmethod
    def load(self): pass

    @abstractmethod
    def clean(self, data): pass

    @abstractmethod
    def process(self, data): pass

    def save(self, data):                # 기본 구현 — 자식이 오버라이드 가능
        print(f"  → 저장: {data}")


class NumberProcessor(DataProcessor):
    def load(self):
        return [1, 2, 3, 4, 5, None, 6, "X"]

    def clean(self, data):
        return [x for x in data if isinstance(x, int)]

    def process(self, data):
        return sum(data) / len(data)


print("  NumberProcessor 실행:")
NumberProcessor().run()


print()
print("=" * 60)
print("6. Protocol — 더 가벼운 인터페이스 (3.8+, 챕터 15)")
print("=" * 60)

from typing import Protocol, runtime_checkable

@runtime_checkable
class Drawable(Protocol):
    """그릴 수 있는 것 — 그냥 draw() 가 있으면 됨 (duck typing)."""
    def draw(self) -> None: ...


class Circle2:
    def draw(self):
        print("  ○ 원 그림")

class Square2:
    def draw(self):
        print("  □ 사각형 그림")

class Useless:
    pass

for obj in [Circle2(), Square2(), Useless()]:
    if isinstance(obj, Drawable):
        obj.draw()
    else:
        print(f"  {type(obj).__name__}은 못 그림")

# Drawable을 명시적으로 상속하지 않아도 OK — 메서드만 있으면 됨
# 이게 챕터 15 (타입 힌트) 의 핵심 — Structural typing


print()
print("=" * 60)
print("7. C#/Java와 비교")
print("=" * 60)

print("""
C#:
  abstract class Shape { abstract double Area(); }
  interface IDrawable { void Draw(); }

Python:
  - 추상 클래스: abc.ABC + @abstractmethod
  - 인터페이스: 직접 키워드 없음
    * 추상 클래스로 흉내내거나
    * typing.Protocol 로 duck-typing 인터페이스
""")
