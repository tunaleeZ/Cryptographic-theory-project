"""Các hệ mật mã thay thế: Shift, Multiplicative, Affine."""

from __future__ import annotations

from core.alphabet_mapping import ALPHABETS
from core.modular_arithmetic import gcd, modinv


def _transform_char(ch: str, index: int, alphabet: str, shift: int) -> str:
    if not ch.isalpha() and not ch.isdigit():
        return ch
    lower = ch.lower()
    if lower not in alphabet:
        return ch
    base = alphabet.index(lower)
    new_index = (base + shift) % len(alphabet)
    out = alphabet[new_index]
    return out.upper() if ch.isupper() else out


def shift_encrypt(text: str, key: int, alphabet: str = "Z26", trace: bool = False) -> str:
    """Mã hóa Shift Cipher trong Z26 hoặc Z36."""
    alphabet_letters = ALPHABETS[alphabet]
    result = []
    for ch in text:
        lower = ch.lower()
        if lower in alphabet_letters:
            idx = alphabet_letters.index(lower)
            enc = (idx + key) % len(alphabet_letters)
            out = alphabet_letters[enc]
            result.append(out.upper() if ch.isupper() else out)
        else:
            result.append(ch)
    if trace:
        print(f"Shift encryption over {alphabet} with key {key}: {' '.join(result)}")
    return "".join(result)


def shift_decrypt(text: str, key: int, alphabet: str = "Z26", trace: bool = False) -> str:
    return shift_encrypt(text, -key % len(ALPHABETS[alphabet]), alphabet, trace)


def multiplicative_encrypt(text: str, key: int, alphabet: str = "Z36", trace: bool = False) -> str:
    modulus = len(ALPHABETS[alphabet])
    if gcd(key, modulus) != 1:
        raise ValueError(f"Khóa {key} không khả nghịch modulo {modulus} (gcd != 1)")
    alphabet_letters = ALPHABETS[alphabet]
    result = []
    for ch in text:
        lower = ch.lower()
        if lower in alphabet_letters:
            idx = alphabet_letters.index(lower)
            enc = (idx * key) % modulus
            out = alphabet_letters[enc]
            result.append(out.upper() if ch.isupper() else out)
        else:
            result.append(ch)
    if trace:
        print(f"Multiplicative encryption with key {key} over {alphabet}: {' '.join(result)}")
    return "".join(result)


def multiplicative_decrypt(text: str, key: int, alphabet: str = "Z36", trace: bool = False) -> str:
    modulus = len(ALPHABETS[alphabet])
    if gcd(key, modulus) != 1:
        raise ValueError(f"Khóa {key} không khả nghịch modulo {modulus} (gcd != 1)")
    inv = modinv(key, modulus)
    return multiplicative_encrypt(text, inv, alphabet, trace)


def affine_encrypt(text: str, k1: int, k2: int, alphabet: str = "Z36", trace: bool = False) -> str:
    modulus = len(ALPHABETS[alphabet])
    if gcd(k1, modulus) != 1:
        raise ValueError(f"Khóa k1={k1} không khả nghịch modulo {modulus} (gcd(k1,{modulus}) != 1)")
    result = []
    for ch in text:
        lower = ch.lower()
        if lower in ALPHABETS[alphabet]:
            idx = ALPHABETS[alphabet].index(lower)
            enc = (k1 * idx + k2) % modulus
            out = ALPHABETS[alphabet][enc]
            result.append(out.upper() if ch.isupper() else out)
        else:
            result.append(ch)
    if trace:
        print(f"Affine encryption with (k1={k1}, k2={k2}) over {alphabet}: {' '.join(result)}")
    return "".join(result)


def affine_decrypt(text: str, k1: int, k2: int, alphabet: str = "Z36", trace: bool = False) -> str:
    modulus = len(ALPHABETS[alphabet])
    if gcd(k1, modulus) != 1:
        raise ValueError(f"Khóa k1={k1} không khả nghịch modulo {modulus} (gcd(k1,{modulus}) != 1)")
    inv = modinv(k1, modulus)
    result = []
    for ch in text:
        lower = ch.lower()
        if lower in ALPHABETS[alphabet]:
            idx = ALPHABETS[alphabet].index(lower)
            dec = (inv * (idx - k2)) % modulus
            out = ALPHABETS[alphabet][dec]
            result.append(out.upper() if ch.isupper() else out)
        else:
            result.append(ch)
    if trace:
        print(f"Affine decryption with (k1={k1}, k2={k2}) over {alphabet}: {' '.join(result)}")
    return "".join(result)
