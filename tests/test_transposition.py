from classical.transposition import rail_fence_decrypt, rail_fence_encrypt


def test_rail_fence_roundtrip():
    ct = rail_fence_encrypt("WEAREDISCOVEREDFLEEATONCE", 3)
    assert rail_fence_decrypt(ct, 3) == "WEAREDISCOVEREDFLEEATONCE"
