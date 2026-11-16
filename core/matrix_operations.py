"""Ma trận và phép toán ma trận modulo."""

from __future__ import annotations

from typing import List

from core.modular_arithmetic import egcd, gcd


Matrix = List[List[int]]


def matrix_multiply(a: Matrix, b: Matrix) -> Matrix:
    """Nhân 2 ma trận vuông cùng kích thước."""
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("Kích thước ma trận không phù hợp")
    rows, cols = len(a), len(b[0])
    out = [[0 for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            total = 0
            for k in range(len(b)):
                total += a[i][k] * b[k][j]
            out[i][j] = total
    return out


def matrix_vector_multiply(matrix: Matrix, vector: List[int]) -> List[int]:
    """Nhân ma trận với vector cột."""
    if len(matrix[0]) != len(vector):
        raise ValueError("Kích thước ma trận và vector không phù hợp")
    return [sum(matrix[i][j] * vector[j] for j in range(len(vector))) for i in range(len(matrix))]


def transpose(matrix: Matrix) -> Matrix:
    return [list(row) for row in zip(*matrix)] if matrix else []


def determinant_mod(matrix: Matrix, modulus: int) -> int:
    """Tính định thức theo modulo modulus bằng khử Gauss hoặc đệ quy."""
    n = len(matrix)
    if n == 0:
        return 1
    if n == 1:
        return matrix[0][0] % modulus
    if n == 2:
        return (matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) % modulus
    total = 0
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in matrix[1:]]
        sign = -1 if j % 2 else 1
        total = (total + sign * matrix[0][j] * determinant_mod(minor, modulus)) % modulus
    return total


def adjugate_mod(matrix: Matrix, modulus: int) -> Matrix:
    """Tính ma trận phụ hợp (adjugate) modulo modulus cho ma trận vuông."""
    n = len(matrix)
    adj = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [row[:j] + row[j + 1:] for row in (matrix[:i] + matrix[i + 1:])]
            cofactor = ((-1) ** (i + j)) * determinant_mod(minor, modulus)
            adj[j][i] = cofactor % modulus
    return adj


def invert_matrix_mod(matrix: Matrix, modulus: int) -> Matrix:
    """Tìm ma trận nghịch đảo mod m nếu tồn tại. Nếu gcd(det, modulus) != 1 thì ném ValueError."""
    n = len(matrix)
    det = determinant_mod(matrix, modulus)
    if gcd(det, modulus) != 1:
        raise ValueError(f"Ma trận không khả nghịch modulo {modulus}: gcd(det(A), {modulus}) = {gcd(det, modulus)}")
    adj = adjugate_mod(matrix, modulus)
    det_inv = None
    for candidate in range(modulus):
        if (det * candidate) % modulus == 1:
            det_inv = candidate
            break
    if det_inv is None:
        raise ValueError(f"Không tìm thấy nghịch đảo của định thức modulo {modulus}")
    return [[(adj[i][j] * det_inv) % modulus for j in range(n)] for i in range(n)]
