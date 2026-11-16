from classical.substitution import affine_decrypt, affine_encrypt, multiplicative_decrypt, multiplicative_encrypt, shift_decrypt, shift_encrypt


def test_shift_cipher():
    assert shift_encrypt("HELLO", 3, alphabet="Z26") == "KHOOR"
    assert shift_decrypt("KHOOR", 3, alphabet="Z26") == "HELLO"


def test_multiplicative_cipher():
    assert multiplicative_encrypt("HELLO", 5, alphabet="Z36") == "9UTT8"


def test_affine_invalid_key():
    try:
        affine_encrypt("HELLO", 6, 8, alphabet="Z36")
        assert False, "invalid key must be rejected"
    except ValueError:
        pass
