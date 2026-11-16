"""Modular arithmetic helpers used by classical and modern ciphers."""

from __future__ import annotations


def gcd(a: int, b: int) -> int:
    """Tính ước chung lớn nhất theo thuật toán Euclid."""
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def egcd(a: int, b: int):
    """Thuật toán Euclid mở rộng: trả về (x, y, gcd) sao cho a*x + b*y = gcd(a, b)."""
    if b == 0:
        return (1, 0, abs(a))
    x1, y1, g = egcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return x, y, g


def modinv(a: int, n: int) -> int:
    """Tìm nghịch đảo nhân của a theo modulo n. Ném ValueError nếu gcd(a,n) != 1."""
    g = gcd(a, n)
    if g != 1:
        raise ValueError(f"Không tồn tại nghịch đảo của {a} modulo {n}: gcd({a},{n}) = {g}")
    x, _, _ = egcd(a, n)
    return x % n


def normalize_mod(value: int, modulus: int) -> int:
    """Đưa giá trị về khoảng [0, modulus)."""
    if modulus <= 0:
        raise ValueError("Modulus phải > 0")
    return value % modulus


def zn_values(n: int):
    """Trả về tập Zn = {0,1,...,n-1}."""
    return list(range(n))


def zn_star(n: int):
    """Trả về tập Zn* gồm các phần tử nguyên tố cùng nhau với n."""
    return [x for x in range(n) if gcd(x, n) == 1]
