"""Mật mã chuyển vị: Rail Fence, Columnar Transposition, Double Transposition."""

from __future__ import annotations


def rail_fence_encrypt(text: str, rails: int) -> str:
    if rails <= 1:
        return text
    pattern = list(range(rails)) + list(range(rails - 2, 0, -1))
    rows = ["" for _ in range(rails)]
    idx = 0
    for ch in text:
        rows[pattern[idx % len(pattern)]] += ch
        idx += 1
    return "".join(rows)


def rail_fence_decrypt(text: str, rails: int) -> str:
    if rails <= 1:
        return text
    pattern = list(range(rails)) + list(range(rails - 2, 0, -1))
    rail_lengths = [0 for _ in range(rails)]
    idx = 0
    for ch in text:
        rail_lengths[pattern[idx % len(pattern)]] += 1
        idx += 1
    rail_text = []
    pos = 0
    for i in range(rails):
        rail_text.append(text[pos:pos + rail_lengths[i]])
        pos += rail_lengths[i]
    rows = {i: rail_text[i] for i in range(rails)}
    result = []
    current = 0
    for i in range(len(text)):
        rail = pattern[current % len(pattern)]
        result.append(rows[rail][0])
        rows[rail] = rows[rail][1:]
        current += 1
    return "".join(result)


def _columnar_key_order(key):
    order = sorted(range(len(key)), key=lambda i: key[i])
    return order


def columnar_transposition_encrypt(text: str, key: tuple[int, ...]) -> str:
    if not key:
        raise ValueError("Khóa không hợp lệ")
    rows = len(key)
    pad = "x" if len(text) % rows else ""
    padded = text + pad * (rows - len(text) % rows) if len(text) % rows else text
    cols = len(padded) // rows
    grid = [list(padded[r * cols:(r + 1) * cols]) for r in range(rows)]
    order = _columnar_key_order(key)
    out = []
    for idx in order:
        for r in range(rows):
            out.append(grid[r][idx])
    return "".join(out)


def columnar_transposition_decrypt(text: str, key: tuple[int, ...]) -> str:
    if not key:
        raise ValueError("Khóa không hợp lệ")
    rows = len(key)
    cols = (len(text) + rows - 1) // rows
    inverse = [0] * rows
    for pos, k in enumerate(key):
        inverse[k - 1] = pos
    out = [None] * len(text)
    idx = 0
    for col in range(rows):
        for row in range(cols):
            if idx < len(text):
                out[col + row * rows] = text[idx]
                idx += 1
    return "".join(out)


def double_transposition_encrypt(text: str, key1: tuple[int, ...], key2: tuple[int, ...]) -> str:
    return columnar_transposition_encrypt(columnar_transposition_encrypt(text, key1), key2)


def double_transposition_decrypt(text: str, key1: tuple[int, ...], key2: tuple[int, ...]) -> str:
    return columnar_transposition_decrypt(columnar_transposition_decrypt(text, key2), key1)
