# Truthy / Falsy 데모
# if 문에서 bool이 아닌 값을 직접 쓸 때 어떻게 판정되는가
# 실행: python 06_truthy_falsy.py

print("=" * 50)
print("Falsy 값들 — if 에서 False처럼 취급")
print("=" * 50)

falsy_values = [
    False,
    None,
    0,
    0.0,
    0j,         # 복소수 0
    "",         # 빈 문자열
    [],         # 빈 리스트
    (),         # 빈 튜플
    {},         # 빈 딕셔너리
    set(),      # 빈 집합
]

for v in falsy_values:
    if v:
        print(f"  {v!r:>10} → True (이건 안 나옴)")
    else:
        print(f"  {v!r:>10} → False ✓")


print()
print("=" * 50)
print("Truthy 값들 — if 에서 True처럼 취급")
print("=" * 50)

truthy_values = [
    True,
    1,
    -1,         # 0이 아니면 됨 (음수도 truthy)
    0.0001,
    "False",    # 문자열 'False'도 비어있지 않으면 truthy!
    " ",        # 공백 한 칸도 truthy
    [0],        # 비어있지 않으니 truthy (안의 값과 무관)
    [None],
    {0: 0},     # 빈 딕셔너리만 falsy
]

for v in truthy_values:
    if v:
        print(f"  {v!r:>10} → True ✓")


print()
print("=" * 50)
print("실전 패턴")
print("=" * 50)

# 1. 빈 문자열 / None 한 번에 검사
def greet(name):
    if not name:                # name이 None이거나 "" 이면
        return "이름을 입력하세요."
    return f"안녕, {name}!"

print(greet(""))                # 이름을 입력하세요.
print(greet(None))              # 이름을 입력하세요.
print(greet("Claude"))          # 안녕, Claude!


# 2. 빈 리스트 검사
items = []
if items:
    print("처리할 항목 있음")
else:
    print("처리할 항목 없음")    # 이게 출력됨


# 3. 기본값 설정 — or 활용
config = {}
host = config.get("host") or "localhost"   # config["host"]가 없거나 빈 문자열이면 "localhost"
print(f"host = {host}")


# 4. ⚠️ 함정: 0과 None 구분 필요할 때
def fetch_user_age(uid):
    # 0살일 수도 있다! (이론상)
    return None             # 또는 0, 5, 30 등

age = fetch_user_age(123)
if age:                          # 0이면 여기로 안 들어가버림 (버그 가능성)
    print(f"나이: {age}")
else:
    print("나이 모름")

# 더 정확하게:
if age is not None:              # None인지만 명확히 검사
    print(f"나이(정확): {age}")
else:
    print("나이 모름(정확)")
