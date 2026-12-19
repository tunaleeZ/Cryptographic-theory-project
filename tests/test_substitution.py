import pytest

from classical.substitution import (
    affine_decrypt,
    affine_encrypt,
    multiplicative_decrypt,
    multiplicative_encrypt,
    shift_decrypt,
    shift_encrypt,
)


def test_shift_cipher():
    assert shift_encrypt("HELLO", 3, alphabet="Z26") == "KHOOR"
    assert shift_decrypt("KHOOR", 3, alphabet="Z26") == "HELLO"


def test_multiplicative_cipher_valid_z36():
    assert multiplicative_encrypt("hello", 5, alphabet="Z36") == "9utt8"
    assert multiplicative_decrypt("9utt8", 5, alphabet="Z36") == "hello"

    # Khi đầu vào có chữ hoa trên Z36, ký tự mã hóa sang chữ số (0-9) không có phân biệt hoa/thường
    assert multiplicative_encrypt("HELLO", 5, alphabet="Z36") == "9UTT8"
    assert multiplicative_decrypt("9UTT8", 5, alphabet="Z36").lower() == "hello"

    plaintext = "crypto 2026"
    ciphertext = multiplicative_encrypt(plaintext, 7, alphabet="Z36")
    assert multiplicative_decrypt(ciphertext, 7, alphabet="Z36") == plaintext


@pytest.mark.parametrize("invalid_key", [9, 6, 0, 12, 18])
def test_multiplicative_invalid_key_z36(invalid_key):
    with pytest.raises(ValueError, match="không khả nghịch modulo 36"):
        multiplicative_encrypt("HELLO", invalid_key, alphabet="Z36")
    with pytest.raises(ValueError, match="không khả nghịch modulo 36"):
        multiplicative_decrypt("HELLO", invalid_key, alphabet="Z36")


def test_multiplicative_key_9_valid_z26():
    ciphertext = multiplicative_encrypt("HELLO", 9, alphabet="Z26")
    assert multiplicative_decrypt(ciphertext, 9, alphabet="Z26") == "HELLO"


def test_affine_valid_z36():
    plaintext = "hello 2026"
    ciphertext = affine_encrypt(plaintext, 7, 8, alphabet="Z36")
    assert affine_decrypt(ciphertext, 7, 8, alphabet="Z36") == plaintext


def test_affine_invalid_key():
    with pytest.raises(ValueError, match="không khả nghịch modulo 36"):
        affine_encrypt("HELLO", 6, 8, alphabet="Z36")
    with pytest.raises(ValueError, match="không khả nghịch modulo 36"):
        affine_decrypt("HELLO", 6, 8, alphabet="Z36")
