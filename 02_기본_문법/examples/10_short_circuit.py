# 단축 평가 (Short-Circuit Evaluation)
# 실행: python 10_short_circuit.py

print("=" * 60)
print("1. 부수 효과 함수 정의")
print("=" * 60)

def truthy_with_log():
    print("  → truthy_with_log() 호출됨")
    return True

def falsy_with_log():
    print("  → falsy_with_log() 호출됨")
    return False


print()
print("=" * 60)
print("2. and 단축 평가 — 왼쪽이 False면 오른쪽 안 봄")
print("=" * 60)

print("[A] False and truthy_with_log():")
result = False and truthy_with_log()       # 함수 안 불림
print(f"    결과: {result}\n")

print("[B] True and truthy_with_log():")
result = True and truthy_with_log()        # 함수 불림 (오른쪽 봐야 결과 결정)
print(f"    결과: {result}\n")

print("[C] True and falsy_with_log():")
result = True and falsy_with_log()
print(f"    결과: {result}")


print()
print("=" * 60)
print("3. or 단축 평가 — 왼쪽이 True면 오른쪽 안 봄")
print("=" * 60)

print("[A] True or truthy_with_log():")
result = True or truthy_with_log()         # 함수 안 불림
print(f"    결과: {result}\n")

print("[B] False or truthy_with_log():")
result = False or truthy_with_log()        # 함수 불림
print(f"    결과: {result}\n")


print()
print("=" * 60)
print("4. ⭐ 진짜 활용 — 가드 패턴 (안전 호출)")
print("=" * 60)

# x가 None이면 .upper() 호출 안 함 (None은 upper 없으니 AttributeError 났을 것)
def maybe_upper(x):
    # 단축 평가 덕에 x is None일 때 x.upper() 안 불림
    return x is not None and x.upper()
    #      └─ False면 ─────┘   └─ 평가 안 됨

print(f"maybe_upper('hi')  = {maybe_upper('hi')}")
print(f"maybe_upper(None)  = {maybe_upper(None)}    (AttributeError 안 남)")


print()
print("=" * 60)
print("5. ⭐ 또 다른 활용 — 기본값 패턴 (or)")
print("=" * 60)

def get_name(config):
    # config['name'] 이 None/빈문자열/0/[]/... 이면 '익명' 사용
    return config.get("name") or "익명"

print(f"name = 'Bob' :  {get_name({'name': 'Bob'})}")
print(f"name = ''    :  {get_name({'name': ''})}")
print(f"name 없음    :  {get_name({})}")


print()
print("=" * 60)
print("6. ⚠️ 충격적 진실 — Python의 and/or는 bool을 반환하지 않음")
print("=" * 60)

# C/C++/C#: && / || 는 항상 bool (0 또는 1) 반환
# Python: and/or 는 평가 결과 객체 자체를 반환

print(f"5 and 7   = {5 and 7}      (둘 다 truthy → 마지막 값)")
print(f"0 and 7   = {0 and 7}      (0이 falsy → 0 자체 반환)")
print(f"5 or 7    = {5 or 7}       (5가 truthy → 5 자체 반환)")
print(f"0 or 7    = {0 or 7}       (0이 falsy → 7 반환)")
print(f"'' or 'X' = {'' or 'X'}    (빈 문자열은 falsy)")
print(f"None or 'X' = {None or 'X'}  (None은 falsy)")

# 그래서 이런 패턴이 자주 보임
name = ""
display = name or "익명"               # name이 빈 문자열이면 "익명"
print(f"\ndisplay = {display}")

config = None
host = (config or {}).get("host", "localhost")
print(f"host    = {host}")             # config가 None이어도 에러 안 남


print()
print("=" * 60)
print("정리")
print("=" * 60)
print("""
1. and: 왼쪽이 False/falsy면 오른쪽 안 봄 → 왼쪽 값 반환
2. or : 왼쪽이 True/truthy면 오른쪽 안 봄 → 왼쪽 값 반환
3. 활용:
   - 가드: x is not None and x.method()
   - 기본값: name or "익명"
   - dict 안전 접근: (config or {}).get(...)
""")
