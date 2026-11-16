from modern.aes import aes_decrypt, aes_encrypt


def test_aes_vector():
    key = "000102030405060708090A0B0C0D0E0F"
    plaintext = "00112233445566778899AABBCCDDEEFF"
    expected = "69C4E0D86A7B0430D8CDB78070B4C55A"
    ciphertext = aes_encrypt(plaintext, key)
    assert ciphertext == expected
    assert aes_decrypt(ciphertext, key) == plaintext
