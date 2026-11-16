from classical.vigenere import vigenere_decrypt, vigenere_encrypt


def test_vigenere_roundtrip():
    ct = vigenere_encrypt("HELLO WORLD", "KEY")
    assert vigenere_decrypt(ct, "KEY") == "HELLO WORLD"
