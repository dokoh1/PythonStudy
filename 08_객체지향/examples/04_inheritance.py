# 상속 (단일) — super(), override
# 실행: python 04_inheritance.py

print("=" * 60)
print("1. 기본 상속")
print("=" * 60)

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"  {self.name}: (소리)")

    def info(self):
        print(f"  나는 {self.name}, {type(self).__name__}")


class Dog(Animal):                          # Animal 상속
    def __init__(self, name, breed):
        super().__init__(name)              # 부모 __init__ 호출
        self.breed = breed

    def speak(self):                        # 메서드 오버라이드
        print(f"  {self.name}({self.breed}): 멍멍!")


class Cat(Animal):
    def speak(self):
        print(f"  {self.name}: 야옹!")


# 부모 클래스도 사용 가능
a = Animal("동물")
a.speak()
a.info()

# 자식 클래스
d = Dog("뽀삐", "푸들")
d.speak()                                    # 오버라이드된 메서드
d.info()                                     # 상속받은 메서드

c = Cat("초롱")
c.speak()


print()
print("=" * 60)
print("2. super() — 부모 메서드 호출")
print("=" * 60)

class Logger:
    def __init__(self, prefix="[LOG]"):
        self.prefix = prefix

    def log(self, msg):
        print(f"  {self.prefix} {msg}")


class TimedLogger(Logger):
    def __init__(self, prefix="[TIMED]"):
        super().__init__(prefix)

    def log(self, msg):
        import time
        now = time.strftime("%H:%M:%S")
        super().log(f"{now} - {msg}")        # 부모의 log 활용

t = TimedLogger()
t.log("프로그램 시작")
t.log("작업 처리 중")


print()
print("=" * 60)
print("3. isinstance / issubclass")
print("=" * 60)

print(f"  isinstance(d, Dog)     = {isinstance(d, Dog)}")
print(f"  isinstance(d, Animal)  = {isinstance(d, Animal)}    ← 부모도 True")
print(f"  isinstance(d, Cat)     = {isinstance(d, Cat)}")
print(f"  issubclass(Dog, Animal)= {issubclass(Dog, Animal)}")
print(f"  issubclass(Animal, Dog)= {issubclass(Animal, Dog)}")

# 여러 타입 한 번에 체크 (튜플)
print(f"  isinstance(c, (Dog, Cat)) = {isinstance(c, (Dog, Cat))}")


print()
print("=" * 60)
print("4. 다형성 — 같은 인터페이스, 다른 구현")
print("=" * 60)

animals = [Dog("뽀삐", "푸들"), Cat("초롱"), Dog("초코", "리트리버")]

for a in animals:
    a.speak()                                # 각자 자기 방식으로


print()
print("=" * 60)
print("5. 모든 클래스의 조상 — object")
print("=" * 60)

class Foo:                                   # = class Foo(object):
    pass

print(f"  Foo.__bases__        = {Foo.__bases__}")
print(f"  Foo.__mro__          = {Foo.__mro__}")
print(f"  issubclass(Foo, object) = {issubclass(Foo, object)}")

# object가 모든 매직 메서드 기본 구현 제공
f = Foo()
print(f"  repr(f) = {repr(f)}    (object.__repr__ 기본 형식)")
print(f"  hash(f) = {hash(f)}     (object 기본 해시)")


print()
print("=" * 60)
print("6. 메서드 호출 흐름 시각화")
print("=" * 60)

class A:
    def hello(self):
        print("    A.hello 호출")

class B(A):
    def hello(self):
        print("    B.hello 시작")
        super().hello()                      # → A.hello
        print("    B.hello 끝")

class C(B):
    def hello(self):
        print("  C.hello 시작")
        super().hello()                      # → B.hello
        print("  C.hello 끝")

C().hello()
# 출력 흐름:
#   C 시작
#     B 시작
#       A 호출
#     B 끝
#   C 끝
