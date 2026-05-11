# 인스턴스 변수 vs 클래스 변수 + Mutable 함정
# 실행: python 02_attributes.py

print("=" * 60)
print("1. 클래스 변수 — 모든 인스턴스가 공유")
print("=" * 60)

class Dog:
    species = "Canis familiaris"          # 클래스 변수

    def __init__(self, name):
        self.name = name                   # 인스턴스 변수

d1 = Dog("뽀삐")
d2 = Dog("초코")

print(f"  d1.species = {d1.species}")
print(f"  d2.species = {d2.species}")
print(f"  Dog.species = {Dog.species}")

# 클래스 변수 수정 — 모든 인스턴스에 반영
Dog.species = "개"
print(f"  Dog.species = '개' 변경 후:")
print(f"    d1.species = {d1.species}")
print(f"    d2.species = {d2.species}")


print()
print("=" * 60)
print("2. ⚠️ 인스턴스에서 클래스 변수에 할당하면?")
print("=" * 60)

class Counter:
    total = 0                              # 클래스 변수

c1 = Counter()
c2 = Counter()

# 인스턴스를 통해 같은 이름에 할당하면 — 새 인스턴스 변수가 생김!
c1.total = 100
print(f"  c1.total    = {c1.total}    (인스턴스 변수로 새로 생김)")
print(f"  c2.total    = {c2.total}    (클래스 변수 그대로)")
print(f"  Counter.total = {Counter.total}    (클래스 변수 그대로)")

# 클래스 변수를 진짜 바꾸려면 클래스로 접근
Counter.total = 999
print(f"\n  Counter.total = 999 변경 후:")
print(f"    c1.total      = {c1.total}    (인스턴스 변수가 가림)")
print(f"    c2.total      = {c2.total}    (클래스 변수 따라옴)")


print()
print("=" * 60)
print("3. ⚠️ Mutable 클래스 변수 — 가장 흔한 함정")
print("=" * 60)

class BadDog:
    tricks = []                            # ❌ 모든 인스턴스가 같은 리스트 공유

    def __init__(self, name):
        self.name = name

    def add_trick(self, trick):
        self.tricks.append(trick)          # 클래스 변수 리스트를 수정!

bad1 = BadDog("뽀삐")
bad2 = BadDog("초코")
bad1.add_trick("앉아")
bad2.add_trick("굴러")
print(f"  bad1.tricks = {bad1.tricks}")     # ['앉아', '굴러'] — 둘이 섞임!
print(f"  bad2.tricks = {bad2.tricks}")     # 같음

# 해결 — __init__ 안에서 새로 만들기
class GoodDog:
    def __init__(self, name):
        self.name = name
        self.tricks = []                    # ✅ 인스턴스마다 새 리스트

    def add_trick(self, trick):
        self.tricks.append(trick)

good1 = GoodDog("뽀삐")
good2 = GoodDog("초코")
good1.add_trick("앉아")
good2.add_trick("굴러")
print(f"\n  [수정 후]")
print(f"  good1.tricks = {good1.tricks}")
print(f"  good2.tricks = {good2.tricks}")


print()
print("=" * 60)
print("4. 클래스 변수의 정당한 활용 — 상수, 카운터")
print("=" * 60)

class User:
    MAX_NAME_LENGTH = 50                   # 상수처럼
    _instance_count = 0                    # 모든 인스턴스 개수

    def __init__(self, name):
        if len(name) > User.MAX_NAME_LENGTH:
            raise ValueError("이름 너무 김")
        self.name = name
        User._instance_count += 1

    @classmethod
    def get_count(cls):
        return cls._instance_count

u1 = User("Alice")
u2 = User("Bob")
u3 = User("Charlie")
print(f"  생성된 User 수: {User.get_count()}")


print()
print("=" * 60)
print("5. 클래스 변수 자체 검사 — __dict__")
print("=" * 60)

class Foo:
    cls_var = "I am class var"

    def __init__(self):
        self.inst_var = "I am instance var"

f = Foo()
print(f"  Foo.__dict__:")
for k, v in Foo.__dict__.items():
    if not k.startswith("_"):
        print(f"    {k} = {v}")

print(f"\n  f.__dict__:    {f.__dict__}")   # 인스턴스 변수만
