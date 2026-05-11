# 가장 단순한 파이썬 프로그램
# 실행: python hello.py

print("Hello, Python!")

# C++의 std::cout, C#의 Console.WriteLine과 같은 역할.
# - 세미콜론 없음
# - 줄바꿈(\n)은 print가 자동으로 붙여줌
# - main() 함수 없이 파일 자체가 실행됨

# 여러 값 한꺼번에 출력 (공백으로 구분)
print("이름:", "Claude", "버전:", 4.7)
print("오도경 입니다.", 4.25)
# 끝 문자 바꾸기 (기본은 "\n")
print("줄바꿈 없음 → ", end="" )
print("이어서 출력됨")

# 구분자 바꾸기 (기본은 " ")
print("a", "b", "c", sep=" / ")
