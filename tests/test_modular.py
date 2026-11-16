from core.modular_arithmetic import egcd, gcd, modinv


def test_gcd_and_inversion():
    assert gcd(48, 18) == 6
    assert gcd(17, 26) == 1
    x, y, g = egcd(17, 26)
    assert g == 1
    assert (17 * x + 26 * y) == 1
    assert modinv(5, 26) == 21


def test_modinv_invalid():
    try:
        modinv(6, 36)
        assert False, "should reject gcd != 1"
    except ValueError:
        pass
