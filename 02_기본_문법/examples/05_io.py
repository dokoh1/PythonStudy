# input / print 실습 — 사용자 입력을 받아 처리
# 실행: python 05_io.py
#
# 자동 실행이 아니라 사용자 입력을 받는 스크립트.
# VSCode에서 F5로 실행하면 통합 터미널에 입력하면 됨.

print("=" * 50)
print("이름과 나이를 받아보겠습니다")
print("=" * 50)

name = input("이름을 입력하세요: ")           # 항상 str로 받음
age_str = input("나이를 입력하세요: ")        # 입력은 str

# 숫자가 필요하면 int()로 변환 (실패하면 ValueError)
try:
    age = int(age_str)
except ValueError:
    print(f"⚠ '{age_str}'은(는) 숫자가 아닙니다. 0으로 가정.")
    age = 0

print()
print(f"안녕하세요, {name}님! 나이는 {age}세군요.")

# 5년 뒤
print(f"5년 뒤엔 {age + 5}세입니다.")

# 성인 여부
if age >= 18:
    print("성인입니다.")
else:
    print(f"성인까지 {18 - age}년 남았습니다.")


print()
print("=" * 50)
print("입력을 한 줄로 처리 (자주 쓰는 패턴)")
print("=" * 50)

# input() + 변환을 한 줄에 — 대표적인 파이썬 관용구
year = int(input("태어난 연도? "))
print(f"올해 {2026 - year}살이 되시는군요.")


# 여러 값을 한 줄에 받기 — split()으로 자르기 (챕터 4/6)
print()
nums_input = input("숫자 3개를 공백으로 구분해서 입력 (예: 1 2 3): ")
parts = nums_input.split()                          # ['1', '2', '3']
nums = [int(p) for p in parts]                      # 컴프리헨션으로 모두 int 변환
print(f"입력 = {nums}")
print(f"합   = {sum(nums)}")
print(f"평균 = {sum(nums) / len(nums)}")
