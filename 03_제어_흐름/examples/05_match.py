# match / case — 패턴 매칭 (Python 3.10+)
# C/C++/C#의 switch보다 훨씬 강력 (Rust/Scala/Haskell의 그것)
# 실행: python 05_match.py

print("=" * 50)
print("1. switch 흉내 — 단순 값 비교")
print("=" * 50)

def status_message(code):
    match code:
        case 200:
            return "OK"
        case 201 | 204:                # OR 패턴 (여러 값을 한 case에)
            return "Success (no body)"
        case 404:
            return "Not Found"
        case 500:
            return "Server Error"
        case _:                        # default
            return f"Unknown: {code}"

for c in [200, 201, 404, 999]:
    print(f"  {c} → {status_message(c)}")

# ⚠ fall-through 없음. C의 case 1: case 2: 누적 X. 명시적으로 | 사용.


print()
print("=" * 50)
print("2. 튜플 분해")
print("=" * 50)

def describe_point(point):
    match point:
        case (0, 0):
            return "원점"
        case (x, 0):
            return f"x축 위, x={x}"
        case (0, y):
            return f"y축 위, y={y}"
        case (x, y):
            return f"좌표 ({x}, {y})"
        case _:
            return "튜플 아님"

for p in [(0, 0), (5, 0), (0, 3), (4, 7), "abc"]:
    print(f"  {p} → {describe_point(p)}")


print()
print("=" * 50)
print("3. 리스트 / 시퀀스 패턴 + * 와일드카드")
print("=" * 50)

def describe_list(items):
    match items:
        case []:
            return "빈 리스트"
        case [x]:
            return f"하나만: {x}"
        case [x, y]:
            return f"두 개: {x}, {y}"
        case [x, *rest]:                # 첫 + 나머지
            return f"첫 {x}, 나머지 {rest}"

for L in [[], [1], [1, 2], [1, 2, 3, 4, 5]]:
    print(f"  {L} → {describe_list(L)}")


print()
print("=" * 50)
print("4. 가드 (when 절) — case 패턴 if 조건")
print("=" * 50)

def categorize(age):
    match age:
        case n if n < 0:
            return "잘못된 나이"
        case 0:
            return "갓난아이"
        case n if n < 13:
            return "어린이"
        case n if n < 20:
            return "청소년"
        case n if n < 65:
            return "성인"
        case _:
            return "노인"

for a in [-1, 0, 7, 15, 30, 70]:
    print(f"  {a}세 → {categorize(a)}")


print()
print("=" * 50)
print("5. 클래스 패턴 — 객체 분해")
print("=" * 50)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Point({self.x}, {self.y})"

class Circle:
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius

def describe_shape(shape):
    match shape:
        case Point(x=0, y=0):
            return "원점에 있는 Point"
        case Point(x=x, y=y):
            return f"Point({x}, {y})"
        case Circle(center=Point(x=0, y=0), radius=r):
            return f"원점 중심 Circle, r={r}"
        case Circle(center=c, radius=r):
            return f"Circle center={c}, r={r}"
        case _:
            return "모르는 모양"

shapes = [
    Point(0, 0),
    Point(3, 4),
    Circle(Point(0, 0), 5),
    Circle(Point(1, 1), 2),
]
for s in shapes:
    print(f"  → {describe_shape(s)}")


print()
print("=" * 50)
print("6. 딕셔너리 패턴")
print("=" * 50)

def handle_event(event):
    match event:
        case {"type": "click", "x": x, "y": y}:
            return f"클릭: ({x}, {y})"
        case {"type": "key", "code": code}:
            return f"키: {code}"
        case {"type": t}:
            return f"알 수 없는 이벤트: {t}"
        case _:
            return "이벤트 형식 아님"

events = [
    {"type": "click", "x": 100, "y": 200},
    {"type": "key", "code": "Enter"},
    {"type": "scroll"},
    "not an event",
]
for e in events:
    print(f"  {e} → {handle_event(e)}")
