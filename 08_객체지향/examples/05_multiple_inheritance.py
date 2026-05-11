# 다중 상속, MRO, Mixin 패턴
# 실행: python 05_multiple_inheritance.py

print("=" * 60)
print("1. 단순 다중 상속")
print("=" * 60)

class Swimmer:
    def swim(self):
        print(f"  {self.name}이(가) 수영함")

class Flyer:
    def fly(self):
        print(f"  {self.name}이(가) 날아감")

class Duck(Swimmer, Flyer):           # 둘 다 상속!
    def __init__(self, name):
        self.name = name

d = Duck("도널드")
d.swim()
d.fly()
print(f"  isinstance(d, Swimmer) = {isinstance(d, Swimmer)}")
print(f"  isinstance(d, Flyer)   = {isinstance(d, Flyer)}")


print()
print("=" * 60)
print("2. MRO — Method Resolution Order")
print("=" * 60)

class A:
    def hello(self):
        print("  A.hello")

class B(A):
    def hello(self):
        print("  B.hello")

class C(A):
    def hello(self):
        print("  C.hello")

class D(B, C):
    pass

d = D()
d.hello()                              # 누구의 hello? → MRO 따라

print(f"\n  D.__mro__:")
for i, cls in enumerate(D.__mro__):
    print(f"    [{i}] {cls.__name__}")

# 순서: D → B → C → A → object (C3 선형화)
# D.hello() 호출 시 D에 없으니 다음(B)으로 — B.hello 실행


print()
print("=" * 60)
print("3. 다이아몬드 상속 — A를 B, C가 상속, D가 둘 다 상속")
print("=" * 60)

class Base:
    def greet(self):
        print("  Base.greet")

class Left(Base):
    def greet(self):
        print("  Left.greet 시작")
        super().greet()
        print("  Left.greet 끝")

class Right(Base):
    def greet(self):
        print("  Right.greet 시작")
        super().greet()
        print("  Right.greet 끝")

class Diamond(Left, Right):
    def greet(self):
        print("Diamond.greet 시작")
        super().greet()
        print("Diamond.greet 끝")

print(f"  MRO: {[c.__name__ for c in Diamond.__mro__]}")
print()
Diamond().greet()
# 호출 흐름:
#   Diamond.greet → super() = Left
#     Left.greet → super() = Right (MRO 순서!)
#       Right.greet → super() = Base
#         Base.greet
# super()는 MRO의 다음 클래스를 가리킴. 부모만 보지 않음.


print()
print("=" * 60)
print("4. Mixin 패턴 — 실용적 다중 상속")
print("=" * 60)

class LoggerMixin:
    def log(self, msg):
        print(f"  [LOG] {type(self).__name__}: {msg}")

class SerializerMixin:
    def to_dict(self):
        return {k: v for k, v in self.__dict__.items() if not k.startswith("_")}

class TimestampMixin:
    def __init__(self):
        import time
        self._created = time.time()

    def age(self):
        import time
        return time.time() - self._created

# 본 클래스
class User(LoggerMixin, SerializerMixin, TimestampMixin):
    def __init__(self, name, email):
        super().__init__()              # TimestampMixin.__init__
        self.name = name
        self.email = email

u = User("Bob", "bob@example.com")
u.log("created")
print(f"  to_dict: {u.to_dict()}")
import time; time.sleep(0.5)
print(f"  age (초): {u.age():.2f}")


print()
print("=" * 60)
print("5. ⚠️ 다중 상속 충돌 — 같은 이름 메서드")
print("=" * 60)

class Walker:
    def move(self):
        print("  걸어감")

class Driver:
    def move(self):
        print("  운전함")

class Person(Walker, Driver):
    pass

# Walker가 먼저 나오므로 Walker.move
Person().move()

# 명시적으로 부르려면
class PersonExplicit(Walker, Driver):
    def move(self):
        Walker.move(self)
        Driver.move(self)

PersonExplicit().move()


print()
print("=" * 60)
print("6. C# / Java와 비교")
print("=" * 60)

print("""
C#:
  - 클래스는 단일 상속만 (extends)
  - interface는 여러 개 구현 가능 (implements)
  - 다이아몬드 문제 회피

C++:
  - 다중 상속 가능
  - virtual 키워드로 다이아몬드 문제 해결

Python:
  - 다중 상속 가능
  - MRO (C3 선형화) 가 자동 해결
  - Mixin 패턴 권장
""")
