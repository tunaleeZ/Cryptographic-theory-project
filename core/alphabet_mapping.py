"""Bảng ánh xạ ký tự cho các hệ thống mật mã cổ điển."""

from __future__ import annotations


ALPHABETS = {
    "Z26": "abcdefghijklmnopqrstuvwxyz",
    "Z36": "abcdefghijklmnopqrstuvwxyz0123456789",
}


def normalize_text(text: str, alphabet_name: str = "Z26") -> str:
    """Chuyển về chữ thường và giữ nguyên khoảng trắng/ký tự không thuộc bảng."""
    alphabet = ALPHABETS[alphabet_name]
    return "".join(ch.lower() if ch.isalpha() else ch for ch in text)


def char_to_index(ch: str, alphabet_name: str = "Z26") -> int:
    """Chuyển ký tự thành chỉ số trong bảng chữ cái tương ứng."""
    alphabet = ALPHABETS[alphabet_name]
    ch = ch.lower()
    if ch in alphabet:
        return alphabet.index(ch)
    raise ValueError(f"Ký tự '{ch}' không nằm trong bảng {alphabet_name}")


def index_to_char(index: int, alphabet_name: str = "Z26") -> str:
    """Chuyển số về ký tự theo bảng đã chọn."""
    alphabet = ALPHABETS[alphabet_name]
    if not 0 <= index < len(alphabet):
        raise ValueError(f"Chỉ số {index} ngoài phạm vi bảng {alphabet_name}")
    return alphabet[index]


def map_plaintext(text: str, alphabet_name: str = "Z26") -> str:
    """Chuẩn hóa văn bản cho phép xử lý từ a-z hoặc a-z/0-9."""
    alphabet = ALPHABETS[alphabet_name]
    out = []
    for ch in text.lower():
        if ch.isalpha() and ch in alphabet:
            out.append(ch)
        elif ch.isdigit() and alphabet_name == "Z36" and ch in "0123456789":
            out.append(ch)
        elif ch == " ":
            out.append(" ")
        else:
            out.append(ch)
    return "".join(out)
