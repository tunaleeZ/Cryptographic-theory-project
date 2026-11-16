"""Phân tích tần suất và đề xuất khóa từ ciphertext."""

from __future__ import annotations

from core.alphabet_mapping import ALPHABETS
from core.modular_arithmetic import gcd, modinv

ENGLISH_FREQ = {
    'a': 8.2, 'b': 1.5, 'c': 2.8, 'd': 4.3, 'e': 12.7, 'f': 2.2, 'g': 2.0,
    'h': 6.1, 'i': 6.9, 'j': 0.2, 'k': 0.8, 'l': 4.0, 'm': 2.4, 'n': 6.7,
    'o': 7.5, 'p': 1.9, 'q': 0.1, 'r': 5.9, 's': 6.3, 't': 9.1, 'u': 2.8,
    'v': 1.0, 'w': 2.4, 'x': 0.2, 'y': 2.0, 'z': 0.1
}


def score_text(text: str) -> float:
    text = text.lower()
    letters = [ch for ch in text if ch.isalpha()]
    if not letters:
        return 0.0
    score = 0.0
    for ch in letters:
        score += ENGLISH_FREQ.get(ch, 0.0)
    return score / len(letters)


def guess_shift_key(ciphertext: str) -> list[tuple[int, str]]:
    candidates = []
    alphabet = ALPHABETS['Z26']
    for key in range(len(alphabet)):
        plain = ''.join(alphabet[(alphabet.index(ch) - key) % len(alphabet)] for ch in ciphertext.lower() if ch in alphabet)
        candidates.append((key, plain))
    candidates.sort(key=lambda item: score_text(item[1]), reverse=True)
    return candidates[:5]


def solve_affine_cipher(ciphertext: str) -> list[tuple[int, int, str]]:
    alphabet = ALPHABETS['Z26']
    candidates = []
    letters = [ch for ch in ciphertext.lower() if ch in alphabet]
    for k1 in range(1, 26):
        if gcd(k1, 26) != 1:
            continue
        inv = modinv(k1, 26)
        for k2 in range(26):
            plain = []
            for ch in letters:
                idx = alphabet.index(ch)
                dec = (inv * (idx - k2)) % 26
                plain.append(alphabet[dec])
            candidates.append((k1, k2, ''.join(plain)))
    candidates.sort(key=lambda x: score_text(x[2]), reverse=True)
    return candidates[:10]
