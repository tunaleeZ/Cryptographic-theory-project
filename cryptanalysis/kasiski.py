"""Kasiski test cho Vigenere."""

from __future__ import annotations


def kasiski_test(ciphertext: str, min_len: int = 3) -> list[tuple[str, list[int], int]]:
    repeats = {}
    for i in range(len(ciphertext)):
        for j in range(i + min_len, len(ciphertext)+1):
            block = ciphertext[i:j]
            if len(block) < min_len:
                continue
            if block in repeats:
                repeats.setdefault(block, []).append(i)
            else:
                repeats[block] = [i]
    candidates = []
    for block, positions in repeats.items():
        if len(positions) > 1:
            distances = []
            for idx in range(1, len(positions)):
                distances.append(positions[idx] - positions[idx-1])
            gcd_value = 0
            for value in distances:
                gcd_value = __import__('math').gcd(gcd_value, value) if gcd_value else value
            candidates.append((block, positions, gcd_value))
    return candidates
