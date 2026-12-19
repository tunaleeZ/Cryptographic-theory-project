"""Giao diện dòng lệnh cho dự án mật mã với demo tương tác từng bước."""

from __future__ import annotations

from classical.autokey import autokey_decrypt, autokey_encrypt
from classical.hill import hill_decrypt, hill_encrypt
from classical.substitution import (
    affine_decrypt,
    affine_encrypt,
    multiplicative_decrypt,
    multiplicative_encrypt,
    shift_decrypt,
    shift_encrypt,
)
from classical.vigenere import vigenere_decrypt, vigenere_encrypt
from core.alphabet_mapping import ALPHABETS
from core.matrix_operations import determinant_mod
from core.modular_arithmetic import gcd, modinv
from modern.aes import aes_decrypt, aes_encrypt
from modern.des import des_decrypt, des_encrypt


def _print_banner(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def _print_result(label: str, value: str) -> None:
    print(f"{label}: {value}")


def _print_pass_fail(ok: bool, reason: str) -> None:
    status = "PASS" if ok else "FAIL"
    print(f"Kết luận: {status}")
    print(f"Lý do: {reason}")


def _read_nonempty(prompt: str) -> str:
    value = input(prompt).strip()
    if not value:
        raise ValueError("Dữ liệu nhập không được rỗng.")
    return value


def _parse_matrix(raw: str) -> list[list[int]]:
    rows = [part.strip() for part in raw.split(";") if part.strip()]
    if not rows:
        raise ValueError("Ma trận không hợp lệ.")
    matrix = []
    for row in rows:
        vals = [int(x.strip()) for x in row.split(",") if x.strip()]
        if not vals:
            raise ValueError("Dòng ma trận không hợp lệ.")
        matrix.append(vals)
    if any(len(r) != len(matrix[0]) for r in matrix):
        raise ValueError("Ma trận phải là hình vuông.")
    return matrix


def demo_shift() -> None:
    _print_banner("DEMO: SHIFT CIPHER")
    text = _read_nonempty("Nhập plaintext: ")
    key = int(_read_nonempty("Nhập key (số nguyên): "))
    alphabet = input("Nhập alphabet [Z26/Z36] (mặc định Z26): ").strip().upper() or "Z26"
    if alphabet not in ALPHABETS:
        _print_pass_fail(False, f"Alphabet '{alphabet}' không hợp lệ. Chỉ hỗ trợ Z26 hoặc Z36.")
        return
    letters = ALPHABETS[alphabet]
    print("Bước 1: Xử lý từng ký tự")
    cipher = []
    for ch in text:
        lower = ch.lower()
        if lower in letters:
            idx = letters.index(lower)
            enc = (idx + key) % len(letters)
            out = letters[enc]
            cipher.append(out.upper() if ch.isupper() else out)
            print(f"  {ch} -> idx={idx}, E(x)=({idx}+{key}) mod {len(letters)} = {enc} -> {out}")
        else:
            cipher.append(ch)
    cipher_text = "".join(cipher)
    dec = shift_decrypt(cipher_text, key, alphabet)
    _print_result("Ciphertext", cipher_text)
    _print_result("Decrypted", dec)
    ok = dec == text
    _print_pass_fail(ok, "Giải mã quay về đúng plaintext" if ok else f"Giải mã không khớp: {dec!r} != {text!r}")


def demo_multiplicative() -> None:
    _print_banner("DEMO: MULTIPLICATIVE CIPHER")
    text = _read_nonempty("Nhập plaintext: ")
    key = int(_read_nonempty("Nhập key (phải khả nghịch với 36): "))
    alphabet = "Z36"
    g = gcd(key, 36)
    print("Bước 1: Kiểm tra khả nghịch")
    print(f"  gcd({key}, 36) = {g}")
    if g != 1:
        print(f"  Không tồn tại nghịch đảo {key}^(-1) mod 36 vì gcd({key}, 36) = {g} != 1.")
        print("  Ánh xạ E(x) = (x * K) mod 36 không đơn ánh (nhiều ký tự rõ trùng 1 ký tự mã),")
        print("  nên không thể giải mã duy nhất để khôi phục bản rõ.")
        _print_pass_fail(False, f"Từ chối khóa K={key} trên Z36 vì không khả nghịch (gcd({key}, 36) = {g} != 1).")
        return
    inv = modinv(key, 36)
    print(f"  Khóa hợp lệ: {key}^(-1) mod 36 = {inv}")
    print("Bước 2: Mã hóa từng ký tự")
    cipher = []
    for ch in text:
        lower = ch.lower()
        if lower in ALPHABETS[alphabet]:
            idx = ALPHABETS[alphabet].index(lower)
            enc = (idx * key) % 36
            out = ALPHABETS[alphabet][enc]
            cipher.append(out.upper() if ch.isupper() else out)
            print(f"  {ch} -> idx={idx}, E(x)=({idx}*{key}) mod 36 = {enc} -> {out}")
        else:
            cipher.append(ch)
    cipher_text = "".join(cipher)
    dec = multiplicative_decrypt(cipher_text, key, alphabet)
    _print_result("Ciphertext", cipher_text)
    _print_result("Decrypted", dec)
    ok = dec.lower() == text.lower()
    _print_pass_fail(ok, "Giải mã khớp plaintext (không phân biệt hoa/thường trên Z36)" if ok else f"Mã hóa/giải mã không khớp: {dec!r} != {text!r}")


def demo_affine() -> None:
    _print_banner("DEMO: AFFINE CIPHER")
    text = _read_nonempty("Nhập plaintext: ")
    k1 = int(_read_nonempty("Nhập k1: "))
    k2 = int(_read_nonempty("Nhập k2: "))
    alphabet = "Z36"
    print("Bước 1: Kiểm tra nghịch đảo của k1")
    print(f"  gcd({k1}, 36) = {gcd(k1, 36)}")
    if gcd(k1, 36) != 1:
        _print_pass_fail(False, f"k1={k1} không khả nghịch modulo 36 nên affine không hợp lệ.")
        return
    inv = __import__("core.modular_arithmetic", fromlist=["modinv"]).modinv(k1, 36)
    print(f"  k1_inverse = {inv}")
    cipher = []
    for ch in text:
        lower = ch.lower()
        if lower in ALPHABETS[alphabet]:
            idx = ALPHABETS[alphabet].index(lower)
            enc = (k1 * idx + k2) % 36
            out = ALPHABETS[alphabet][enc]
            cipher.append(out.upper() if ch.isupper() else out)
            print(f"  {ch} -> idx={idx}, E(x)=({k1}*{idx}+{k2}) mod 36 = {enc} -> {out}")
        else:
            cipher.append(ch)
    cipher_text = "".join(cipher)
    dec = affine_decrypt(cipher_text, k1, k2, alphabet)
    _print_result("Ciphertext", cipher_text)
    _print_result("Decrypted", dec)
    ok = dec == text
    _print_pass_fail(ok, "Affine decrypt khớp với plaintext" if ok else f"Affine không khớp: {dec!r} != {text!r}")


def demo_vigenere() -> None:
    _print_banner("DEMO: VIGENERE CIPHER")
    text = _read_nonempty("Nhập plaintext: ")
    key = _read_nonempty("Nhập key: ")
    alphabet = "Z26"
    letters = ALPHABETS[alphabet]
    print("Bước 1: Sinh key stream")
    key_letters = "".join(ch.lower() for ch in key if ch.isalpha())
    if not key_letters:
        _print_pass_fail(False, "Khóa Vigenere rỗng hoặc không chứa chữ cái.")
        return
    print(f"  key stream = {key_letters}")
    cipher = []
    j = 0
    for ch in text:
        lower = ch.lower()
        if lower in letters:
            plain_index = letters.index(lower)
            key_index = letters.index(key_letters[j % len(key_letters)])
            cipher_index = (plain_index + key_index) % len(letters)
            out = letters[cipher_index]
            cipher.append(out.upper() if ch.isupper() else out)
            print(f"  {ch} -> idx={plain_index}, key={key_letters[j % len(key_letters)]} -> ({plain_index}+{key_index}) mod 26 = {cipher_index} -> {out}")
            j += 1
        else:
            cipher.append(ch)
    cipher_text = "".join(cipher)
    dec = vigenere_decrypt(cipher_text, key, alphabet)
    _print_result("Ciphertext", cipher_text)
    _print_result("Decrypted", dec)
    ok = dec == text
    _print_pass_fail(ok, "Vigenere round-trip đúng" if ok else f"Round-trip sai: {dec!r} != {text!r}")


def demo_autokey() -> None:
    _print_banner("DEMO: AUTOKEY CIPHER")
    text = _read_nonempty("Nhập plaintext: ")
    key = _read_nonempty("Nhập key: ")
    alphabet = "Z26"
    letters = ALPHABETS[alphabet]
    print("Bước 1: Tạo key stream theo autokey")
    key_letters = "".join(ch.lower() for ch in key if ch.isalpha())
    if not key_letters:
        _print_pass_fail(False, "Khóa Autokey không hợp lệ.")
        return
    plain_chars = []
    cipher = []
    for ch in text:
        lower = ch.lower()
        if lower in letters:
            plain_index = letters.index(lower)
            if len(plain_chars) < len(key_letters):
                key_char = key_letters[len(plain_chars)]
            else:
                key_char = plain_chars[len(plain_chars) - len(key_letters)]
            key_index = letters.index(key_char)
            cipher_index = (plain_index + key_index) % len(letters)
            out = letters[cipher_index]
            cipher.append(out.upper() if ch.isupper() else out)
            plain_chars.append(lower)
            print(f"  {ch} -> key={key_char}, ({plain_index}+{key_index}) mod 26 = {cipher_index} -> {out}")
        else:
            cipher.append(ch)
    cipher_text = "".join(cipher)
    dec = autokey_decrypt(cipher_text, key, alphabet)
    _print_result("Ciphertext", cipher_text)
    _print_result("Decrypted", dec)
    ok = dec == text
    _print_pass_fail(ok, "Autokey khôi phục đúng plaintext" if ok else f"Autokey không khôi phục đúng: {dec!r} != {text!r}")


def demo_hill() -> None:
    _print_banner("DEMO: HILL CIPHER")
    text = _read_nonempty("Nhập plaintext: ")
    matrix_raw = _read_nonempty("Nhập ma trận vuông 2x2 hoặc 3x3 dạng 'a,b;c,d': ")
    key = _parse_matrix(matrix_raw)
    det = determinant_mod(key, 26)
    print(f"Bước 1: Kiểm tra định thức det(K) = {det}")
    print(f"  gcd(det(K), 26) = {gcd(det, 26)}")
    if gcd(det, 26) != 1:
        _print_pass_fail(False, f"Khóa ma trận không khả nghịch vì gcd(det(K), 26) != 1.")
        return
    cipher = hill_encrypt(text, key, alphabet="Z26", trace=False)
    dec = hill_decrypt(cipher, key, alphabet="Z26", trace=False)
    _print_result("Ciphertext", cipher)
    _print_result("Decrypted", dec)
    ok = dec == text.lower().replace(" ", "")
    _print_pass_fail(ok, "Hill round-trip đúng" if ok else f"Hill không khôi phục đúng: {dec!r} != {text.lower().replace(' ', '')!r}")


def demo_des() -> None:
    _print_banner("DEMO: DES")
    text = _read_nonempty("Nhập plaintext hex 16 ký tự: ")
    key = _read_nonempty("Nhập key hex 16 ký tự: ")
    if len(text) != 16 or len(key) != 16:
        _print_pass_fail(False, "DES yêu cầu plaintext và key phải là hex 16 ký tự (64-bit).")
        return
    print("Bước 1: Chạy DES theo Feistel")
    cipher = des_encrypt(text, key)
    dec = des_decrypt(cipher, key)
    _print_result("Ciphertext", cipher)
    _print_result("Decrypted", dec)
    ok = dec.upper() == text.upper()
    _print_pass_fail(ok, "DES chặn 64-bit khôi phục đúng plaintext" if ok else f"DES không khôi phục đúng: {dec.upper()} != {text.upper()}")


def demo_aes() -> None:
    _print_banner("DEMO: AES-128")
    text = _read_nonempty("Nhập plaintext hex 32 ký tự: ")
    key = _read_nonempty("Nhập key hex 32 ký tự: ")
    if len(text) != 32 or len(key) != 32:
        _print_pass_fail(False, "AES-128 yêu cầu plaintext và key phải là hex 32 ký tự (128-bit).")
        return
    print("Bước 1: Chạy AES-128 theo AddRoundKey, SubBytes, ShiftRows, MixColumns")
    cipher = aes_encrypt(text, key)
    dec = aes_decrypt(cipher, key)
    _print_result("Ciphertext", cipher)
    _print_result("Decrypted", dec)
    ok = dec.upper() == text.upper()
    _print_pass_fail(ok, "AES-128 khôi phục đúng plaintext" if ok else f"AES-128 không khôi phục đúng: {dec.upper()} != {text.upper()}")


def demo_all() -> None:
    _print_banner("DEMO TỔNG HỢP TỪNG BÀI")
    print("Bạn có thể chạy từng phần riêng lẻ để xem từng bước một.")
    demo_shift()
    demo_multiplicative()
    demo_affine()
    demo_vigenere()
    demo_autokey()
    demo_hill()
    demo_des()
    demo_aes()


def show_main_menu() -> None:
    print("\n========== CRYPTOGRAPHY PROJECT ==========")
    print("1. Demo Shift Cipher")
    print("2. Demo Multiplicative Cipher")
    print("3. Demo Affine Cipher")
    print("4. Demo Vigenere Cipher")
    print("5. Demo Autokey Cipher")
    print("6. Demo Hill Cipher")
    print("7. Demo DES")
    print("8. Demo AES-128")
    print("9. Demo tổng hợp tất cả bài")
    print("10. Chạy toàn bộ test")
    print("0. Thoát")


def main() -> None:
    while True:
        show_main_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "0":
            print("Tạm biệt.")
            break
        elif choice == "10":
            import subprocess
            print("\nBắt đầu chạy pytest -q trong terminal tương tác...")
            subprocess.run(["python3", "-m", "pytest", "-q"], check=False)
        elif choice == "1":
            demo_shift()
        elif choice == "2":
            demo_multiplicative()
        elif choice == "3":
            demo_affine()
        elif choice == "4":
            demo_vigenere()
        elif choice == "5":
            demo_autokey()
        elif choice == "6":
            demo_hill()
        elif choice == "7":
            demo_des()
        elif choice == "8":
            demo_aes()
        elif choice == "9":
            demo_all()
        else:
            print("Tùy chọn không hợp lệ. Vui lòng chọn từ menu.")
