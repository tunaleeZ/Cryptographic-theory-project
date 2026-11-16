# Cryptography Theory Project

Dự án mô phỏng các hệ mật mã cổ điển và hiện đại bằng Python, bao gồm:

- Modular arithmetic và matrix operations
- Substitution ciphers: Shift, Multiplicative, Affine
- Classical ciphers: Vigenere, Autokey, Hill, Rail Fence, Columnar Transposition
- Cryptanalysis helpers: frequency analysis, brute force, Kasiski
- DES và AES-128 implementations from scratch
- CLI menu for direct use

## Cài đặt

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Chạy test

```bash
pytest -q
```

## Chạy CLI

```bash
python main.py
```
