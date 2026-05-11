# 가장 유명한 함수 함정들
# 실행: python 07_pitfalls.py

print("=" * 50)
print("1. ⚠️ Mutable Default Argument — 가장 유명한 버그")
print("=" * 50)

def add_item_BAD(item, container=[]):    # ❌ 빈 리스트가 함수에 박힘
    container.append(item)
    return container

print(f"  add_item_BAD(1) = {add_item_BAD(1)}")     # [1]
print(f"  add_item_BAD(2) = {add_item_BAD(2)}")     # [1, 2] — !!
print(f"  add_item_BAD(3) = {add_item_BAD(3)}")     # [1, 2, 3] — 누적!

# 모든 호출이 같은 리스트를 공유함
print(f"  default 객체 = {add_item_BAD.__defaults__}")


print()
print("=" * 50)
print("2. 해결 — None 가드 패턴")
print("=" * 50)

def add_item_GOOD(item, container=None):
    if container is None:
        container = []                    # 매 호출마다 새로
    container.append(item)
    return container

print(f"  add_item_GOOD(1) = {add_item_GOOD(1)}")   # [1]
print(f"  add_item_GOOD(2) = {add_item_GOOD(2)}")   # [1] — 매번 새 리스트
print(f"  add_item_GOOD(3) = {add_item_GOOD(3)}")   # [1]


print()
print("=" * 50)
print("3. dict, set 도 마찬가지 함정")
print("=" * 50)

def cache_BAD(key, value, store={}):     # ❌
    store[key] = value
    return store

print(f"  1: {cache_BAD('a', 1)}")
print(f"  2: {cache_BAD('b', 2)}")        # 누적됨!


print()
print("=" * 50)
print("4. 같은 함수 이름 두 번 정의 — 덮어씀 (오버로딩 X)")
print("=" * 50)

def hello():
    print("  첫 번째")

def hello():            # ❌ 오버로딩 아님 — 그냥 덮어씀
    print("  두 번째 (덮어씀)")

hello()                  # 두 번째 출력


print()
print("=" * 50)
print("5. 인자 부족/초과")
print("=" * 50)

def needs_two(a, b):
    return a + b

try:
    needs_two(1)                          # 부족
except TypeError as e:
    print(f"  부족: {e}")

try:
    needs_two(1, 2, 3)                    # 초과
except TypeError as e:
    print(f"  초과: {e}")

try:
    needs_two(1, b=2, a=3)                # 'a' 가 두 번
except TypeError as e:
    print(f"  중복: {e}")


print()
print("=" * 50)
print("6. mutable 객체를 인자로 받을 때 — 의도 안 한 변경")
print("=" * 50)

def append_zero(lst):
    lst.append(0)                          # 호출자의 리스트를 변경!

original = [1, 2, 3]
append_zero(original)
print(f"  original = {original}    (호출자 리스트 변경됨!)")

# 안전하게 — 사본 만들기
def append_zero_safe(lst):
    lst = list(lst)                        # 새 리스트 (참조 끊음)
    lst.append(0)
    return lst

original = [1, 2, 3]
new_list = append_zero_safe(original)
print(f"  original = {original}    (변하지 않음)")
print(f"  new_list = {new_list}")


print()
print("=" * 50)
print("7. is vs == 인자 검사")
print("=" * 50)

def check(value):
    if value is None:                       # ✅ None은 항상 is로
        return "None 입니다"
    if value == 0:                          # 값 비교는 ==
        return "0 입니다"
    return f"값: {value}"

print(f"  check(None) = {check(None)}")
print(f"  check(0)    = {check(0)}")
print(f"  check(False) = {check(False)}")    # ⚠ False == 0 이라 "0 입니다"!
print(f"  check('')   = {check('')}")        # ⚠ '' == 0 은 False라 "값: " 으로


print()
print("=" * 50)
print("정리 — 매번 의식해야 하는 5가지")
print("=" * 50)
print("""
1. 기본값에 [] {} 절대 금지 → None 가드
2. 같은 함수 이름 두 번 정의 = 덮어씀 (오버로딩 없음)
3. mutable 인자는 안 내용 수정에 주의 (참조 공유)
4. None 검사는 ==이 아니라 is None
5. 함수 안에서 외부 변수 수정 시 global / nonlocal 명시
""")
