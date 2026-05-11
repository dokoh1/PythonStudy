# bool은 어떻게 동작하는가? — __bool__과 __len__의 메커니즘
# 실행: python 08_bool_internals.py

print("=" * 50)
print("1. 내장 타입의 __bool__ 직접 호출해보기")
print("=" * 50)

# 평소엔 if x: 라고 쓰지만 사실 내부에선 x.__bool__()이 호출됨
print(f"(0).__bool__()       = {(0).__bool__()}")
print(f"(42).__bool__()      = {(42).__bool__()}")
print(f"(-1).__bool__()      = {(-1).__bool__()}")
print(f"(0.0).__bool__()     = {(0.0).__bool__()}")
print(f"(0.0001).__bool__()  = {(0.0001).__bool__()}")
print(f"True.__bool__()      = {True.__bool__()}")
print(f"None은? bool(None)   = {bool(None)}")    # None은 직접 호출 어려움


print()
print("=" * 50)
print("2. 컬렉션 — __bool__ 없음, __len__ 사용")
print("=" * 50)

# list, str, dict 등은 __bool__이 없음 (있을 수도 있고)
# 대신 __len__을 보고 0이면 False, 아니면 True

print(f"hasattr([], '__bool__') = {hasattr([], '__bool__')}")
print(f"hasattr([], '__len__')  = {hasattr([], '__len__')}")

print(f"[].__len__()        = {[].__len__()}    → bool: {bool([])}")
print(f"[0].__len__()       = {[0].__len__()}    → bool: {bool([0])}")
print(f"''.__len__()        = {''.__len__()}    → bool: {bool('')}")
print(f"'hi'.__len__()      = {'hi'.__len__()}    → bool: {bool('hi')}")
print(f"{{}}.__len__()       = {dict.__len__({})}    → bool: {bool({})}")


print()
print("=" * 50)
print("3. ⭐ 커스텀 클래스 — 직접 진위 정의해보기")
print("=" * 50)

class Bag:
    """가방 — 안에 물건이 있으면 True, 비면 False."""
    def __init__(self):
        self.items = []
    def add(self, item):
        self.items.append(item)

    def __bool__(self):                  # 이 메서드 하나가 모든 걸 결정!
        return len(self.items) > 0

bag = Bag()
print(f"빈 가방: bool(bag) = {bool(bag)}")
if bag:
    print("  → if 가 True")
else:
    print("  → if 가 False (이쪽 출력)")

bag.add("책")
print(f"\n물건 넣은 후: bool(bag) = {bool(bag)}")
if bag:
    print("  → if 가 True (이쪽 출력)")


print()
print("=" * 50)
print("4. __len__만 정의해도 됨 — Python이 알아서 사용")
print("=" * 50)

class Inventory:
    def __init__(self, items):
        self.items = list(items)

    def __len__(self):                   # __bool__ 없지만 __len__ 있음
        return len(self.items)

inv1 = Inventory([])
inv2 = Inventory(["검", "방패"])

print(f"빈 인벤토리: bool = {bool(inv1)}, len = {len(inv1)}")
print(f"채운 인벤토리: bool = {bool(inv2)}, len = {len(inv2)}")

# __bool__과 __len__ 둘 다 있으면 __bool__ 우선
class Both:
    def __bool__(self):
        return True
    def __len__(self):
        return 0      # 0이라도 __bool__이 True니까 True

print(f"\n둘 다 있을 때: bool = {bool(Both())}")    # __bool__ 우선이라 True


print()
print("=" * 50)
print("5. 아무 메서드도 없으면 — 무조건 True")
print("=" * 50)

class Empty:
    pass

e = Empty()
print(f"Empty(): bool = {bool(e)}")     # True
print(f"hasattr(e, '__bool__') = {hasattr(e, '__bool__')}")
print(f"hasattr(e, '__len__')  = {hasattr(e, '__len__')}")
# 둘 다 없으니 기본 True (Python 룰)


print()
print("=" * 50)
print("6. 실전 예시 — 도메인 객체에 의미 부여")
print("=" * 50)

class Score:
    """점수 — 0점은 의미상 'falsy' (게임 시작 안 함)."""
    def __init__(self, value):
        self.value = value
    def __bool__(self):
        return self.value > 0
    def __repr__(self):
        return f"Score({self.value})"

scores = [Score(0), Score(50), Score(100)]
valid_scores = [s for s in scores if s]      # if s — 우리가 정의한 __bool__ 사용
print(f"전체 점수      : {scores}")
print(f"유효 점수만    : {valid_scores}")


print()
print("=" * 50)
print("7. ⚠️ 함정 — __bool__은 bool 반환해야 함")
print("=" * 50)

class BadStr:
    def __bool__(self):
        return "yes"      # ❌ str을 반환

try:
    bool(BadStr())
except TypeError as e:
    print(f"  str 반환 → TypeError: {e}")

class BadInt:
    def __bool__(self):
        return 1          # ❌ Python 3.12: int도 거부 (정확히 bool 요구)

try:
    bool(BadInt())
except TypeError as e:
    print(f"  int 반환 → TypeError: {e}")

# 정확하게 True/False 만 반환해야 함
class GoodImpl:
    def __init__(self, n):
        self.n = n
    def __bool__(self):
        return self.n > 0     # 비교 연산자는 bool 반환 — OK

print(f"  올바른 구현: bool(GoodImpl(5)) = {bool(GoodImpl(5))}")
print(f"  올바른 구현: bool(GoodImpl(0)) = {bool(GoodImpl(0))}")


print()
print("=" * 50)
print("정리 — Python의 진위 판정 규칙")
print("=" * 50)
print("""
bool(x) 호출 시 내부 순서:

  1. x.__bool__() 메서드가 있으면 → 그 결과 사용
  2. 없으면 x.__len__() 호출 → 0이면 False, 아니면 True
  3. 둘 다 없으면 → 무조건 True

이게 전부. 마법이 아니라 규칙.

→ 빈 컬렉션이 False인 이유: __len__이 0을 반환하기 때문
→ None이 False인 이유: NoneType의 __bool__이 False를 반환하기 때문
→ 0이 False인 이유: int.__bool__이 self != 0을 반환하기 때문
""")
