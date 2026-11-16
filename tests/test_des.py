from modern.des import des_decrypt, des_encrypt


def test_des_vector():
    key = "133457799BBCDFF1"
    plaintext = "0123456789ABCDEF"
    expected = "85E813540F0AB405"
    ciphertext = des_encrypt(plaintext, key)
    assert ciphertext == expected
    assert des_decrypt(ciphertext, key) == plaintext
