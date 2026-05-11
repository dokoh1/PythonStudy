# tuple — 불변 시퀀스 + 강력한 언패킹
# 실행: python 03_tuple.py

print("=" * 50)
print("1. 튜플 만들기")
print("=" * 50)

empty = ()
single = (42,)              # ⚠️ 콤마 필수!
not_tuple = (42)            # 그냥 정수 (괄호는 표현식 그룹화)
pair = (1, 2)
triple = 1, 2, 3            # 괄호 없어도 콤마가 튜플 만듦
from_list = tuple([1, 2, 3])

print(f"empty      = {empty}")
print(f"single     = {single}    (1짜리 튜플)")
print(f"not_tuple  = {not_tuple} (그냥 int)")
print(f"type(single) = {type(single).__name__}")
print(f"type(not_tuple) = {type(not_tuple).__name__}")
print(f"triple     = {triple}")


print()
print("=" * 50)
print("2. 튜플은 불변")
print("=" * 50)

t = (1, 2, 3)
print(f"t = {t}")

try:
    t[0] = 99               # ❌
except TypeError as e:
    print(f"t[0] = 99 → TypeError: {e}")

# 새 튜플은 만들 수 있음
t = t + (4, 5)              # (1, 2, 3, 4, 5)
print(f"t + (4, 5) = {t}")


print()
print("=" * 50)
print("3. 언패킹")
print("=" * 50)

point = (3, 4)
x, y = point                # 분해
print(f"x = {x}, y = {y}")

# 한 줄 변수 교환
a, b = 1, 2
a, b = b, a
print(f"교환: a={a}, b={b}")

# 함수에서 여러 값 반환 → 튜플 → 언패킹
def divmod_(a, b):
    return a // b, a % b    # 튜플로 반환

quot, rem = divmod_(17, 5)
print(f"17 ÷ 5 = {quot} 나머지 {rem}")


print()
print("=" * 50)
print("4. ⭐ Starred Unpacking (*)")
print("=" * 50)

nums = [1, 2, 3, 4, 5]

first, *rest = nums
print(f"first={first}, rest={rest}")          # 1, [2,3,4,5]

*init, last = nums
print(f"init={init}, last={last}")             # [1,2,3,4], 5

first, *mid, last = nums
print(f"first={first}, mid={mid}, last={last}")

# 중간 무시
head, _, _, *tail = nums
print(f"head={head}, tail={tail}")             # _ 는 관례적 "버림" 변수


print()
print("=" * 50)
print("5. 함수 반환에 활용 — 명명된 튜플")
print("=" * 50)

# 일반 튜플
def get_user_old():
    return ("Claude", 5, "Python")

name, age, lang = get_user_old()
print(f"{name}, {age}, {lang}")

# namedtuple — 필드 이름 부여 (가독성↑)
from collections import namedtuple
User = namedtuple("User", ["name", "age", "lang"])

def get_user_new():
    return User("Claude", 5, "Python")

u = get_user_new()
print(f"u.name = {u.name}")
print(f"u.age  = {u.age}")
print(f"u.lang = {u.lang}")
# 그냥 튜플처럼 인덱싱도 됨
print(f"u[0]   = {u[0]}")


print()
print("=" * 50)
print("6. 튜플은 dict 키로 가능 (불변이라서)")
print("=" * 50)

# 좌표 → 값 매핑
grid = {
    (0, 0): "원점",
    (1, 0): "오른쪽",
    (0, 1): "위",
}
print(f"grid[(0, 0)] = {grid[(0, 0)]}")

# 리스트는 불변이 아니라서 키로 못 씀
try:
    bad = {[1, 2]: "X"}
except TypeError as e:
    print(f"리스트를 키로 → TypeError: {e}")
