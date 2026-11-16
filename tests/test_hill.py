from classical.hill import hill_decrypt, hill_encrypt


def test_hill_roundtrip():
    key = [[3, 3], [2, 5]]
    ct = hill_encrypt("ACT", key, alphabet="Z26")
    assert hill_decrypt(ct, key, alphabet="Z26") == "ACT"


def test_hill_invalid_key():
    try:
        hill_encrypt("ACT", [[2, 0], [0, 1]], alphabet="Z26")
        assert False, "determinant must be invertible mod 26"
    except ValueError:
        pass
