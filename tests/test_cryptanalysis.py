from cryptanalysis.brute_force import affine_bruteforce, shift_bruteforce


def test_shift_bruteforce():
    candidates = shift_bruteforce("KHOOR")
    assert any("HELLO" in c for c in candidates)


def test_affine_bruteforce():
    candidates = affine_bruteforce("HELLO")
    assert isinstance(candidates, list)
