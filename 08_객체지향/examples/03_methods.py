# 인스턴스 / 클래스 / 정적 메서드
# 실행: python 03_methods.py

print("=" * 60)
print("1. 세 가지 메서드 비교")
print("=" * 60)

class Pizza:
    SIZES = ["S", "M", "L"]

    def __init__(self, size, toppings):
        self.size = size
        self.toppings = toppings

    # 인스턴스 메서드 — self
    def describe(self):
        return f"{self.size} pizza with {', '.join(self.toppings)}"

    # 클래스 메서드 — cls
    @classmethod
    def margherita(cls, size):
        """대안 생성자 — Margherita 피자."""
        return cls(size, ["tomato", "mozzarella", "basil"])

    @classmethod
    def from_string(cls, s):
        """대안 생성자 — 문자열 파싱."""
        size, *toppings = s.split(",")
        return cls(size.strip(), [t.strip() for t in toppings])

    # 정적 메서드 — self/cls 모두 없음
    @staticmethod
    def is_valid_size(size):
        return size in Pizza.SIZES


# 인스턴스 메서드
p1 = Pizza("L", ["pepperoni", "cheese"])
print(f"  인스턴스: {p1.describe()}")

# 클래스 메서드 — 대안 생성자
p2 = Pizza.margherita("M")
print(f"  margherita: {p2.describe()}")

p3 = Pizza.from_string("S, ham, pineapple")
print(f"  from_string: {p3.describe()}")

# 정적 메서드 — 유틸
print(f"  is_valid_size('M'): {Pizza.is_valid_size('M')}")
print(f"  is_valid_size('XXL'): {Pizza.is_valid_size('XXL')}")


print()
print("=" * 60)
print("2. classmethod 의 진가 — 자식 클래스에서 폴리모픽")
print("=" * 60)

class Animal:
    def __init__(self, name):
        self.name = name

    @classmethod
    def create(cls, name):
        return cls(name)                 # cls = 호출한 실제 클래스

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r})"


class Dog(Animal):
    pass

class Cat(Animal):
    pass

print(f"  Animal.create('X') = {Animal.create('X')}")
print(f"  Dog.create('Rex')  = {Dog.create('Rex')}    ← 자동으로 Dog 인스턴스")
print(f"  Cat.create('Tom')  = {Cat.create('Tom')}    ← 자동으로 Cat 인스턴스")

# staticmethod였다면 자식 클래스 정보 못 받음 (cls가 없으니)


print()
print("=" * 60)
print("3. staticmethod의 정당한 사용 — 클래스에 그루핑된 유틸")
print("=" * 60)

class TempConverter:
    @staticmethod
    def c_to_f(c):
        return c * 9 / 5 + 32

    @staticmethod
    def f_to_c(f):
        return (f - 32) * 5 / 9

print(f"  100°C → {TempConverter.c_to_f(100)}°F")
print(f"  32°F → {TempConverter.f_to_c(32)}°C")

# self/cls 안 쓰지만, "온도 변환" 이라는 카테고리로 묶이니 클래스에 둠
# 이런 게 staticmethod의 전형적 용도


print()
print("=" * 60)
print("4. 함수 오버로딩이 없는 Python의 대안")
print("=" * 60)

class Rectangle:
    def __init__(self, *args):
        """
        Rectangle(side)           — 정사각형
        Rectangle(width, height)  — 직사각형
        """
        if len(args) == 1:
            self.width = self.height = args[0]
        elif len(args) == 2:
            self.width, self.height = args
        else:
            raise TypeError(f"1 또는 2 인자 필요, {len(args)} 받음")

    def area(self):
        return self.width * self.height

print(f"  Rectangle(5).area()    = {Rectangle(5).area()}     (정사각형)")
print(f"  Rectangle(3, 4).area() = {Rectangle(3, 4).area()}     (직사각형)")

# 더 깔끔한 방법 — 대안 생성자로 분리
class Square:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @classmethod
    def square(cls, side):
        return cls(side, side)

    @classmethod
    def rect(cls, w, h):
        return cls(w, h)
