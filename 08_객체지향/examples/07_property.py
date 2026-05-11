# @property — getter/setter/계산된 속성
# 실행: python 07_property.py

print("=" * 60)
print("1. 가장 기본 — 속성 접근에 검증 끼우기")
print("=" * 60)

class Person:
    def __init__(self, age):
        self.age = age          # ← 이 할당이 setter 호출

    @property
    def age(self):              # getter — 그냥 p.age 호출
        return self._age

    @age.setter
    def age(self, value):       # setter — p.age = X
        if value < 0:
            raise ValueError("나이는 음수 안 됨")
        self._age = value

p = Person(30)
print(f"  p.age     = {p.age}    (메서드 같지만 () 없음)")

p.age = 31
print(f"  p.age=31 후: {p.age}")

try:
    p.age = -5
except ValueError as e:
    print(f"  p.age=-5 → ValueError: {e}")


print()
print("=" * 60)
print("2. 계산된 속성 — 매번 계산")
print("=" * 60)

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):                      # 매번 계산
        import math
        return math.pi * self.radius ** 2

    @property
    def diameter(self):
        return self.radius * 2

c = Circle(5)
print(f"  c.radius   = {c.radius}")
print(f"  c.area     = {c.area:.2f}    (() 없이도 호출됨)")
print(f"  c.diameter = {c.diameter}")

c.radius = 10                          # 반지름 바꾸면
print(f"\n  반지름 10으로 변경 후:")
print(f"  c.area     = {c.area:.2f}    (자동 재계산)")


print()
print("=" * 60)
print("3. 읽기 전용 속성 (setter 안 정의)")
print("=" * 60)

class Account:
    def __init__(self, initial):
        self._balance = initial

    @property
    def balance(self):                  # getter만
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

acc = Account(1000)
print(f"  acc.balance = {acc.balance}")
acc.deposit(500)
print(f"  500 입금 후: {acc.balance}")

try:
    acc.balance = 999999                # setter 없으니 에러
except AttributeError as e:
    print(f"  직접 할당 시도 → AttributeError: {e}")


print()
print("=" * 60)
print("4. deleter")
print("=" * 60)

class Resource:
    def __init__(self):
        self._handle = "OPEN"

    @property
    def handle(self):
        return self._handle

    @handle.deleter
    def handle(self):
        print("  핸들 해제 중...")
        self._handle = "CLOSED"

r = Resource()
print(f"  r.handle = {r.handle}")
del r.handle                            # deleter 호출
print(f"  r.handle = {r.handle}")


print()
print("=" * 60)
print("5. 실전 — 화씨/섭씨 동기화")
print("=" * 60)

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius          # setter 통해 저장

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("절대영도 이하 안 됨")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5/9

t = Temperature(25)
print(f"  섭씨 25°C → 화씨 {t.fahrenheit}°F")

t.fahrenheit = 100                     # 화씨로 세팅
print(f"  화씨 100°F → 섭씨 {t.celsius:.2f}°C")


print()
print("=" * 60)
print("6. C# property와 비교")
print("=" * 60)

print("""
C#:
  public int Age {
      get { return _age; }
      set { _age = value < 0 ? throw new ArgumentException() : value; }
  }

Python:
  @property
  def age(self):
      return self._age

  @age.setter
  def age(self, value):
      if value < 0:
          raise ValueError()
      self._age = value

→ 호출은 둘 다 obj.Age = 5 (메서드 호출처럼 보이지 않음)
""")
