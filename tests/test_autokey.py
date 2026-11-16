from classical.autokey import autokey_decrypt, autokey_encrypt


def test_autokey_roundtrip():
    ct = autokey_encrypt("HELLO WORLD", "KEY")
    assert autokey_decrypt(ct, "KEY") == "HELLO WORLD"
