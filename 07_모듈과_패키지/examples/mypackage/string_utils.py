"""문자열 유틸."""

import re


def slugify(text):
    """텍스트를 URL-safe slug로 변환.

    예: "Hello World!" → "hello-world"
    """
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)         # 알파넘+공백+- 만 유지
    text = re.sub(r"[\s_]+", "-", text)          # 공백/언더스코어 → -
    return text


def snake_case(text):
    """카멜케이스 → 스네이크.

    예: "HelloWorld" → "hello_world"
    """
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", text)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s).lower()


if __name__ == "__main__":
    print("string_utils 자체 테스트")
    assert slugify("Hello World!") == "hello-world"
    assert snake_case("HelloWorld") == "hello_world"
    print("✅ 통과")
