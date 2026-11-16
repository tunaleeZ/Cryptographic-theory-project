"""Hill Cipher với khóa ma trận trên Z26."""

from __future__ import annotations

from core.alphabet_mapping import ALPHABETS
from core.matrix_operations import invert_matrix_mod, matrix_vector_multiply
from core.modular_arithmetic import gcd


def _prepare_text(text: str, alphabet: str = "Z26") -> str:
    letters = "".join(ch.lower() for ch in text if ch.lower() in ALPHABETS[alphabet])
    return letters


def _block_to_vector(block: str, alphabet: str = "Z26") -> list[int]:
    letters = ALPHABETS[alphabet]
    return [letters.index(ch) for ch in block]


def _vector_to_block(vector: list[int], alphabet: str = "Z26") -> str:
    letters = ALPHABETS[alphabet]
    return "".join(letters[idx % len(letters)] for idx in vector)


def hill_encrypt(text: str, key: list[list[int]], alphabet: str = "Z26", trace: bool = False, padding_char: str = "x") -> str:
    letters = ALPHABETS[alphabet]
    if len(key) == 0 or len(key[0]) != len(key):
        raise ValueError("Khóa Hill phải là ma trận vuông")
    det = 0
    if len(key) == 2:
        det = key[0][0] * key[1][1] - key[0][1] * key[1][0]
    elif len(key) == 3:
        det = (
            key[0][0] * (key[1][1] * key[2][2] - key[1][2] * key[2][1])
            - key[0][1] * (key[1][0] * key[2][2] - key[1][2] * key[2][0])
            + key[0][2] * (key[1][0] * key[2][1] - key[1][1] * key[2][0])
        )
    else:
        raise ValueError("Hiện tại chỉ hỗ trợ ma trận 2x2 hoặc 3x3")
    if gcd(det, len(letters)) != 1:
        raise ValueError(f"Khóa không khả nghịch: gcd(det(K), {len(letters)}) != 1")
    prepared = _prepare_text(text, alphabet)
    if len(prepared) % len(key) != 0:
        pad_len = len(key) - (len(prepared) % len(key))
        prepared += padding_char * pad_len
    out = []
    for i in range(0, len(prepared), len(key)):
        block = prepared[i:i + len(key)]
        vector = _block_to_vector(block, alphabet)
        result = [val % len(letters) for val in matrix_vector_multiply(key, vector)]
        out.append(_vector_to_block(result, alphabet))
    result = "".join(out)
    return result.upper() if any(ch.isupper() for ch in text) else result.lower()


def hill_decrypt(text: str, key: list[list[int]], alphabet: str = "Z26", trace: bool = False, padding_char: str = "x") -> str:
    letters = ALPHABETS[alphabet]
    if len(key) == 0 or len(key[0]) != len(key):
        raise ValueError("Khóa Hill phải là ma trận vuông")
    inv = invert_matrix_mod(key, len(letters))
    prepared = _prepare_text(text, alphabet)
    out = []
    for i in range(0, len(prepared), len(key)):
        block = prepared[i:i + len(key)]
        vector = _block_to_vector(block, alphabet)
        result = [val % len(letters) for val in matrix_vector_multiply(inv, vector)]
        out.append(_vector_to_block(result, alphabet))
    result = "".join(out).rstrip(padding_char)
    return result.upper() if any(ch.isupper() for ch in text) else result.lower()
