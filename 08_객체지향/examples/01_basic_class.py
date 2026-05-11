# 기본 class, __init__, self
# 실행: python 01_basic_class.py

print("=" * 60)
print("1. 가장 단순한 클래스")
print("=" * 60)

class Dog:
    def __init__(self, name, age):       # 생성자
        self.name = name                  # 인스턴스 변수
        self.age = age

    def bark(self):
        print(f"  {self.name}: 멍멍!")

# 인스턴스 생성 — new 없음!
d1 = Dog("뽀삐", 3)
d2 = Dog("초코", 5)

d1.bark()
d2.bark()
print(f"  d1.name = {d1.name}, d1.age = {d1.age}")
print(f"  d2.name = {d2.name}, d2.age = {d2.age}")


print()
print("=" * 60)
print("2. self의 정체 — 명시적 첫 인자")
print("=" * 60)

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"안녕, 나는 {self.name}"

p = Person("Claude")
print(f"  p.greet()        = {p.greet()}")
print(f"  Person.greet(p)  = {Person.greet(p)}    (같음 — Python이 자동으로 p를 self로)")

# self 빼먹으면 에러
class Bad:
    def hello():            # self 없음
        print("hi")

try:
    Bad().hello()
except TypeError as e:
    print(f"  self 빼먹음 → TypeError: {e}")


print()
print("=" * 60)
print("3. 멤버 변수는 __init__에서 self.x = ... 로 생성")
print("=" * 60)

class Counter:
    def __init__(self):
        self.count = 0                   # 여기서 처음 만들어짐

    def increment(self):
        self.count += 1

    def display(self):
        print(f"  count = {self.count}")

c = Counter()
c.display()
c.increment()
c.increment()
c.increment()
c.display()


print()
print("=" * 60)
print("4. 동적으로 속성 추가 — Python의 유연성")
print("=" * 60)

class Empty:
    pass

e = Empty()
e.x = 10                # 동적 속성 추가!
e.y = 20
e.z = "hello"
print(f"  e.x = {e.x}, e.y = {e.y}, e.z = {e.z}")

# C/C++/C#에선 절대 안 되지만 Python은 됨
# 단, 무분별한 사용은 비추 — __slots__로 막을 수 있음


print()
print("=" * 60)
print("5. 인스턴스 검사")
print("=" * 60)

class Animal:
    pass

class Cat(Animal):
    pass

c = Cat()
print(f"  type(c)              = {type(c)}")
print(f"  isinstance(c, Cat)    = {isinstance(c, Cat)}")
print(f"  isinstance(c, Animal) = {isinstance(c, Animal)}    (상속 관계라 True)")
print(f"  isinstance(c, object) = {isinstance(c, object)}    (모든 객체는 object 자식)")
