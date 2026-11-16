"""Brute-force và tìm khóa cho Shift/Affine."""

from __future__ import annotations

from core.alphabet_mapping import ALPHABETS
from core.modular_arithmetic import gcd, modinv


def shift_bruteforce(ciphertext: str, alphabet: str = "Z26") -> list[str]:
    letters = ALPHABETS[alphabet]
    result = []
    for key in range(len(letters)):
        plain = []
        for ch in ciphertext:
            lower = ch.lower()
            if lower in letters:
                idx = letters.index(lower)
                decoded = letters[(idx - key) % len(letters)]
                if ch.isupper():
                    decoded = decoded.upper()
                plain.append(decoded)
            else:
                plain.append(ch)
        result.append(''.join(plain))
    return result


def affine_bruteforce(ciphertext: str, alphabet: str = "Z26") -> list[tuple[int, int, str]]:
    letters = ALPHABETS[alphabet]
    modulus = len(letters)
    result = []
    for k1 in range(1, modulus):
        if gcd(k1, modulus) != 1:
            continue
        inv = modinv(k1, modulus)
        for k2 in range(modulus):
            plain = []
            for ch in ciphertext:
                lower = ch.lower()
                if lower in letters:
                    idx = letters.index(lower)
                    dec = (inv * (idx - k2)) % modulus
                    plain.append(letters[dec])
                else:
                    plain.append(ch)
            result.append((k1, k2, ''.join(plain)))
    return result
