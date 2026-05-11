# 01. 파이썬 소개 & 환경 세팅

## 🎯 이 챕터에서 배우는 것
- 파이썬이 어떤 언어이고 어떻게 동작하는가
- C/C++/C#과 비교해서 가장 큰 차이가 무엇인가
- Windows에서 파이썬을 설치·실행하고, REPL을 써보는 법
- `pip`와 가상환경(`venv`)이 무엇이고 왜 쓰는가

---

## 1. 파이썬이란?

- 1991년 **Guido van Rossum**이 만든 **고수준 인터프리터 언어**
- 특징:
  - **동적 타이핑** — 변수 타입을 미리 선언하지 않음
  - **자동 메모리 관리** — `malloc`/`free`, `new`/`delete` 없음 (참조 카운팅 + GC)
  - **들여쓰기 기반 블록** — `{}` 대신 들여쓰기로 코드 블록 표현
  - **"There should be one obvious way to do it"** — 파이썬의 철학 (`import this` 해보세요)

**주 사용 분야**: 데이터 과학, 머신러닝, 웹 백엔드, 자동화 스크립트, DevOps, 게임 도구.

---

## 2. C/C++/C#과의 핵심 차이

| 항목 | C / C++ | C# | **Python** |
|---|---|---|---|
| 컴파일 | AOT → 네이티브 | JIT → IL → 네이티브 | **인터프리터 (바이트코드 → CPython VM)** |
| 타이핑 | 정적 | 정적 | **동적** (타입 힌트는 선택적) |
| 메모리 | 수동 / RAII | GC | **참조 카운팅 + 사이클 GC** |
| 블록 | `{}` | `{}` | **들여쓰기** |
| 세미콜론 | 필수 | 필수 | **없음** (한 줄 = 한 문장) |
| 헤더/네임스페이스 | `#include` / `namespace` | `using` | **`import`** (모듈 단위) |
| 실행 속도 | 매우 빠름 | 빠름 | **느림** (대신 C 라이브러리로 보완) |
| 개발 속도 | 느림 | 보통 | **매우 빠름** |

> 💡 **핵심 마인드셋**: Python은 "빠르게 짜고 빠르게 결과를 보는" 언어입니다. 성능이 정말 필요한 부분은 C 확장(`numpy`, `pandas` 같은)으로 호출합니다.

---

## 3. 파이썬 버전

- **Python 2** — 이미 단종(EOL 2020년). 절대 신규 프로젝트에 쓰지 마세요.
- **Python 3.x** — 현역. 마이너 버전(3.10, 3.11, 3.12, 3.13...)마다 문법/성능 업그레이드가 들어옴.

**권장**: 가장 최신 안정 버전(현재 시점에서 3.12 이상).

---

## 4. 설치 확인

PowerShell에서:

```powershell
python --version
# 또는
py --version
```

> **`py` 런처**: Windows에 파이썬을 설치하면 `py` 명령이 함께 깔립니다. 여러 버전이 깔려 있을 때 `py -3.12 ...` 식으로 골라 쓸 수 있어요. 일반적으로 `python`보다 `py`를 추천합니다.

설치되지 않았다면:
- [python.org/downloads](https://www.python.org/downloads/) 에서 설치 (설치 시 **"Add python.exe to PATH"** 체크 필수)
- 또는 Microsoft Store에서 "Python 3.x" 검색해 설치

---

## 5. 파이썬 코드 실행 3가지 방법

### (1) REPL — 한 줄씩 즉석 실행
```powershell
python
>>> 1 + 2
3
>>> print("hi")
hi
>>> exit()
```
> **REPL이란?** Read-Eval-Print Loop. 한 줄 입력하면 바로 평가해서 결과를 보여주는 대화형 모드. C/C++엔 없는 개념이고, C#의 `dotnet-script`나 `Roslyn Interactive`와 비슷합니다.

### (2) 스크립트 파일 실행
```powershell
python hello.py
```

### (3) `-c` 옵션 (한 줄 명령)
```powershell
python -c "print(2 ** 10)"
# 1024
```

---

## 6. 코드 실행의 내부 흐름

```
hello.py
   │
   ▼  (파싱 → 컴파일)
바이트코드 (.pyc, __pycache__/ 폴더에 자동 저장)
   │
   ▼
CPython VM (인터프리터)
   │
   ▼
실행 결과
```

- `.pyc`는 **캐시일 뿐**, 사용자가 신경 쓸 필요 없음
- `.exe` 같은 단독 실행 파일이 만들어지지 않음 (배포는 별도 도구 필요 — `PyInstaller` 등)

> **C++/C#과 비교**:
> - C++: `.cpp` → 컴파일 → `.exe` (한 번에 끝)
> - C#: `.cs` → 컴파일 → `.dll`/`.exe` (IL) → 런타임 JIT
> - Python: `.py` → **매 실행마다** 바이트코드 생성/캐시 → VM 해석 (그래서 느림)

---

## 7. `pip` — 패키지 관리자

- C++의 vcpkg/conan, C#의 NuGet에 해당
- 표준 저장소: [PyPI](https://pypi.org)

```powershell
pip install requests          # 패키지 설치
pip uninstall requests        # 제거
pip list                      # 설치된 것 목록
pip show requests             # 특정 패키지 정보
pip install -r requirements.txt   # 파일에서 일괄 설치
```

---

## 8. 가상환경 (`venv`) — **이건 진짜 중요해요**

### 왜 필요한가?
프로젝트 A는 `requests==2.28`, 프로젝트 B는 `requests==2.32`를 써야 한다면? 시스템 전역에 설치하면 충돌이 납니다.

→ **프로젝트마다 독립된 파이썬 환경**을 만드는 도구가 `venv`.

> **C++/C# 대응**:
> - C# `dotnet`: 프로젝트마다 `.csproj` + `bin/`에 격리됨 (자동)
> - C++ vcpkg: 매니페스트 모드 (per-project)
> - **Python은 명시적으로 가상환경을 만들어야** 합니다. 안 하면 전부 전역으로 깔림.

### 만들고 활성화 (PowerShell)
```powershell
# 1. 프로젝트 폴더에서 가상환경 생성 (.venv 폴더가 생김)
python -m venv .venv

# 2. 활성화
.venv\Scripts\Activate.ps1

# 프롬프트가 (.venv) PS D:\... 로 바뀌면 성공
# 이 상태에서 pip install 하면 .venv 안에만 설치됨

# 3. 비활성화
deactivate
```

> ⚠️ **PowerShell 실행 정책**: 처음 `Activate.ps1` 실행 시 막힐 수 있습니다.
> 한 번만 다음을 실행하세요:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

---

## 9. IDE / 에디터

| 도구 | 추천도 | 비고 |
|---|---|---|
| **VS Code** + Python 확장 | ⭐⭐⭐⭐⭐ | 가장 보편적. 가볍고 빠름. |
| **PyCharm** | ⭐⭐⭐⭐ | JetBrains. 무거우나 강력. Community 무료. |
| **Jupyter Notebook** | ⭐⭐⭐⭐ | 데이터 과학·실험에 최적 (`.ipynb`) |
| 메모장 + `python` 명령 | ⭐⭐ | 가능은 함 |

이미 Claude Code/VS Code 환경이라면 **VS Code + Python 확장** 추천.

---

## 10. 첫 코드 — Hello World

```python
print("Hello, Python!")
```

C/C++/C#과 비교하면:

```c
// C
#include <stdio.h>
int main() { printf("Hello!\n"); return 0; }
```
```cpp
// C++
#include <iostream>
int main() { std::cout << "Hello!\n"; }
```
```csharp
// C#
using System;
class Program { static void Main() { Console.WriteLine("Hello!"); } }
```
```python
# Python — 이게 끝
print("Hello, Python!")
```

- `main()` 진입점 **불필요** — 파일 위에서 아래로 그냥 실행
- `#include`/`using` **불필요** — `print`는 내장 함수
- 세미콜론 **없음**, `\n` **자동 추가** (`print` 기본 동작)

---

## 11. ⚠️ Windows PowerShell에서 한글 깨질 때

`print("안녕")` 같은 한글이 `�ȳ�`처럼 깨지면, **PowerShell의 콘솔 코드페이지가 cp949(EUC-KR)** 라서 그렇습니다. Python은 UTF-8로 출력하는데 콘솔이 cp949로 해석해서 깨지는 거예요.

**임시 해결 (현재 PowerShell 세션에서만)**:
```powershell
chcp 65001                              # 콘솔을 UTF-8로
$env:PYTHONIOENCODING = "utf-8"         # Python의 stdout도 UTF-8로
python hello.py                          # 이제 한글 OK
```

**영구 해결 (한 번만 설정)**: PowerShell 프로필에 위 두 줄 추가하거나, 시스템 환경변수에 `PYTHONUTF8=1` 추가.

> 💡 이건 Python 자체의 문제가 아니라 **Windows 콘솔의 레거시 인코딩** 문제예요. macOS/Linux에선 발생하지 않습니다.

---

## 12. 실습 — `examples/` 안의 파일들

| 파일 | 내용 |
|---|---|
| `hello.py` | 첫 Hello World |
| `version_info.py` | 현재 파이썬 버전·플랫폼 정보 출력 |
| `repl_practice.py` | REPL 스타일 표현식들을 스크립트로 실행 |

PowerShell에서 다음과 같이 실행:

```powershell
cd D:\PythonStudy\01_파이썬_소개_및_환경\examples
chcp 65001 ; $env:PYTHONIOENCODING = "utf-8"   # 한글 안 깨지게
python hello.py
python version_info.py
python repl_practice.py
```

---

## ✅ 이 챕터 끝낼 즈음 답할 수 있어야 하는 질문

1. Python은 컴파일 언어인가, 인터프리터 언어인가? (정답: **둘 다**, 바이트코드 컴파일 후 VM 인터프리트)
2. `python` 과 `py`의 차이는?
3. `venv`를 안 쓰면 무슨 문제가 생기는가?
4. C++의 `#include <stdio.h>`에 해당하는 Python 구문은?
5. Python에서 `main()` 함수가 꼭 필요한가? (정답: **아니요**, 다만 관례로 `if __name__ == "__main__":` 패턴은 있음 — 챕터 7에서)

---

## 다음 챕터

→ **02. 기본 문법** — 변수, 자료형, 연산자, 들여쓰기 규칙
