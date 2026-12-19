"""AES-128 implementation. Uses standard GF(2^8) arithmetic and key expansion."""

from __future__ import annotations


S_BOX = [
    0x63, 0x7C, 0x77, 0x7B, 0xF2, 0x6B, 0x6F, 0xC5, 0x30, 0x01, 0x67, 0x2B, 0xFE, 0xD7, 0xAB, 0x76,
    0xCA, 0x82, 0xC9, 0x7D, 0xFA, 0x59, 0x47, 0xF0, 0xAD, 0xD4, 0xA2, 0xAF, 0x9C, 0xA4, 0x72, 0xC0,
    0xB7, 0xFD, 0x93, 0x26, 0x36, 0x3F, 0xF7, 0xCC, 0x34, 0xA5, 0xE5, 0xF1, 0x71, 0xD8, 0x31, 0x15,
    0x04, 0xC7, 0x23, 0xC3, 0x18, 0x96, 0x05, 0x9A, 0x07, 0x12, 0x80, 0xE2, 0xEB, 0x27, 0xB2, 0x75,
    0x09, 0x83, 0x2C, 0x1A, 0x1B, 0x6E, 0x5A, 0xA0, 0x52, 0x3B, 0xD6, 0xB3, 0x29, 0xE3, 0x2F, 0x84,
    0x53, 0xD1, 0x00, 0xED, 0x20, 0xFC, 0xB1, 0x5B, 0x6A, 0xCB, 0xBE, 0x39, 0x4A, 0x4C, 0x58, 0xCF,
    0xD0, 0xEF, 0xAA, 0xFB, 0x43, 0x4D, 0x33, 0x85, 0x45, 0xF9, 0x02, 0x7F, 0x50, 0x3C, 0x9F, 0xA8,
    0x51, 0xA3, 0x40, 0x8F, 0x92, 0x9D, 0x38, 0xF5, 0xBC, 0xB6, 0xDA, 0x21, 0x10, 0xFF, 0xF3, 0xD2,
    0xCD, 0x0C, 0x13, 0xEC, 0x5F, 0x97, 0x44, 0x17, 0xC4, 0xA7, 0x7E, 0x3D, 0x64, 0x5D, 0x19, 0x73,
    0x60, 0x81, 0x4F, 0xDC, 0x22, 0x2A, 0x90, 0x88, 0x46, 0xEE, 0xB8, 0x14, 0xDE, 0x5E, 0x0B, 0xDB,
    0xE0, 0x32, 0x3A, 0x0A, 0x49, 0x06, 0x24, 0x5C, 0xC2, 0xD3, 0xAC, 0x62, 0x91, 0x95, 0xE4, 0x79,
    0xE7, 0xC8, 0x37, 0x6D, 0x8D, 0xD5, 0x4E, 0xA9, 0x6C, 0x56, 0xF4, 0xEA, 0x65, 0x7A, 0xAE, 0x08,
    0xBA, 0x78, 0x25, 0x2E, 0x1C, 0xA6, 0xB4, 0xC6, 0xE8, 0xDD, 0x74, 0x1F, 0x4B, 0xBD, 0x8B, 0x8A,
    0x70, 0x3E, 0xB5, 0x66, 0x48, 0x03, 0xF6, 0x0E, 0x61, 0x35, 0x57, 0xB9, 0x86, 0xC1, 0x1D, 0x9E,
    0xE1, 0xF8, 0x98, 0x11, 0x69, 0xD9, 0x8E, 0x94, 0x9B, 0x1E, 0x87, 0xE9, 0xCE, 0x55, 0x28, 0xDF,
    0x8C, 0xA1, 0x89, 0x0D, 0xBF, 0xE6, 0x42, 0x68, 0x41, 0x99, 0x2D, 0x0F, 0xB0, 0x54, 0xBB, 0x16,
]

INV_S_BOX = [0] * 256
for idx, value in enumerate(S_BOX):
    INV_S_BOX[value] = idx

RCON = [0x00, 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]


def _xtime(value: int) -> int:
    return ((value << 1) ^ 0x1B) & 0xFF if value & 0x80 else (value << 1)


def _mul(a: int, b: int) -> int:
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        b >>= 1
        a = _xtime(a)
    return result


def _sub_word(word: list[int]) -> list[int]:
    return [S_BOX[value] for value in word]


def _rot_word(word: list[int]) -> list[int]:
    return [word[1], word[2], word[3], word[0]]


def _state_to_bytes(state: list[list[int]]) -> list[int]:
    out = []
    for col in range(4):
        for row in range(4):
            out.append(state[row][col])
    return out


def _bytes_to_state(data: bytes) -> list[list[int]]:
    state = [[0 for _ in range(4)] for _ in range(4)]
    for col in range(4):
        for row in range(4):
            state[row][col] = data[col * 4 + row]
    return state


def _add_round_key(state: list[list[int]], key: list[list[int]]) -> None:
    for row in range(4):
        for col in range(4):
            state[row][col] ^= key[row][col]


def _sub_bytes(state: list[list[int]]) -> None:
    for row in range(4):
        for col in range(4):
            state[row][col] = S_BOX[state[row][col]]


def _shift_rows(state: list[list[int]]) -> None:
    state[1] = [state[1][1], state[1][2], state[1][3], state[1][0]]
    state[2] = [state[2][2], state[2][3], state[2][0], state[2][1]]
    state[3] = [state[3][3], state[3][0], state[3][1], state[3][2]]


def _mix_columns(state: list[list[int]]) -> None:
    for col in range(4):
        a0, a1, a2, a3 = [state[row][col] for row in range(4)]
        state[0][col] = _mul(0x02, a0) ^ _mul(0x03, a1) ^ a2 ^ a3
        state[1][col] = a0 ^ _mul(0x02, a1) ^ _mul(0x03, a2) ^ a3
        state[2][col] = a0 ^ a1 ^ _mul(0x02, a2) ^ _mul(0x03, a3)
        state[3][col] = _mul(0x03, a0) ^ a1 ^ a2 ^ _mul(0x02, a3)


def _inv_shift_rows(state: list[list[int]]) -> None:
    state[1] = [state[1][3], state[1][0], state[1][1], state[1][2]]
    state[2] = [state[2][2], state[2][3], state[2][0], state[2][1]]
    state[3] = [state[3][1], state[3][2], state[3][3], state[3][0]]


def _inv_sub_bytes(state: list[list[int]]) -> None:
    for row in range(4):
        for col in range(4):
            state[row][col] = INV_S_BOX[state[row][col]]


def _inv_mix_columns(state: list[list[int]]) -> None:
    for col in range(4):
        a0, a1, a2, a3 = [state[row][col] for row in range(4)]
        state[0][col] = _mul(0x0E, a0) ^ _mul(0x0B, a1) ^ _mul(0x0D, a2) ^ _mul(0x09, a3)
        state[1][col] = _mul(0x09, a0) ^ _mul(0x0E, a1) ^ _mul(0x0B, a2) ^ _mul(0x0D, a3)
        state[2][col] = _mul(0x0D, a0) ^ _mul(0x09, a1) ^ _mul(0x0E, a2) ^ _mul(0x0B, a3)
        state[3][col] = _mul(0x0B, a0) ^ _mul(0x0D, a1) ^ _mul(0x09, a2) ^ _mul(0x0E, a3)


def _words_to_state(words: list[int]) -> list[list[int]]:
    state = [[0 for _ in range(4)] for _ in range(4)]
    for index, word in enumerate(words):
        byte_values = [(word >> 24) & 0xFF, (word >> 16) & 0xFF, (word >> 8) & 0xFF, word & 0xFF]
        for row in range(4):
            state[row][index] = byte_values[row]
    return state


def _expand_key(key_hex: str) -> list[list[list[int]]]:
    key_bytes = bytes.fromhex(key_hex)
    if len(key_bytes) != 16:
        raise ValueError("Khóa AES-128 phải có độ dài 128 bit (16 byte)")
    words = [
        int.from_bytes(key_bytes[i:i + 4], 'big')
        for i in range(0, 16, 4)
    ]
    for i in range(4, 44):
        temp = words[i - 1]
        if i % 4 == 0:
            temp_bytes = [(temp >> 24) & 0xFF, (temp >> 16) & 0xFF, (temp >> 8) & 0xFF, temp & 0xFF]
            temp_bytes = _sub_word(_rot_word(temp_bytes))
            temp_bytes[0] ^= RCON[i // 4]
            temp = int.from_bytes(bytes(temp_bytes), 'big')
        words.append(words[i - 4] ^ temp)
    round_keys = []
    for i in range(11):
        round_keys.append(_words_to_state(words[i * 4:(i + 1) * 4]))
    return round_keys


def _state_hex(state: list[list[int]]) -> str:
    return bytes(_state_to_bytes(state)).hex().upper()


def aes_encrypt(plaintext: str, key_hex: str, trace: bool = False) -> str:
    block = bytes.fromhex(plaintext)
    if len(block) != 16:
        raise ValueError("Plaintext AES phải đúng 128 bit (16 byte)")
    state = _bytes_to_state(block)
    round_keys = _expand_key(key_hex)
    if trace:
        print(f"  [ENCRYPT] State ban đầu         : {_state_hex(state)}")
    _add_round_key(state, round_keys[0])
    if trace:
        print(f"  Vòng  0 | AddRoundKey (RK00={_state_hex(round_keys[0])}) -> {_state_hex(state)}")
    for round_index in range(1, 10):
        _sub_bytes(state)
        sb = _state_hex(state)
        _shift_rows(state)
        sr = _state_hex(state)
        _mix_columns(state)
        mc = _state_hex(state)
        _add_round_key(state, round_keys[round_index])
        if trace:
            print(
                f"  Vòng {round_index:2d} | SubBytes={sb} | ShiftRows={sr} | "
                f"MixColumns={mc} | AddRoundKey(RK{round_index:02d})={_state_hex(state)}"
            )
    _sub_bytes(state)
    sb = _state_hex(state)
    _shift_rows(state)
    sr = _state_hex(state)
    _add_round_key(state, round_keys[10])
    if trace:
        print(
            f"  Vòng 10 | SubBytes={sb} | ShiftRows={sr} | "
            f"AddRoundKey(RK10)={_state_hex(state)}"
        )
    return _state_hex(state)


def aes_decrypt(ciphertext: str, key_hex: str, trace: bool = False) -> str:
    block = bytes.fromhex(ciphertext)
    if len(block) != 16:
        raise ValueError("Ciphertext AES phải đúng 128 bit (16 byte)")
    state = _bytes_to_state(block)
    round_keys = _expand_key(key_hex)
    if trace:
        print(f"  [DECRYPT] Ciphertext ban đầu    : {_state_hex(state)}")
    _add_round_key(state, round_keys[10])
    if trace:
        print(f"  Vòng 10 | AddRoundKey (RK10={_state_hex(round_keys[10])}) -> {_state_hex(state)}")
    for round_index in range(9, 0, -1):
        _inv_shift_rows(state)
        isr = _state_hex(state)
        _inv_sub_bytes(state)
        isb = _state_hex(state)
        _add_round_key(state, round_keys[round_index])
        ark = _state_hex(state)
        _inv_mix_columns(state)
        if trace:
            print(
                f"  Vòng {round_index:2d} | InvShiftRows={isr} | InvSubBytes={isb} | "
                f"AddRoundKey(RK{round_index:02d})={ark} | InvMixColumns={_state_hex(state)}"
            )
    _inv_shift_rows(state)
    isr = _state_hex(state)
    _inv_sub_bytes(state)
    isb = _state_hex(state)
    _add_round_key(state, round_keys[0])
    if trace:
        print(
            f"  Vòng  0 | InvShiftRows={isr} | InvSubBytes={isb} | "
            f"AddRoundKey(RK00)={_state_hex(state)}"
        )
    return _state_hex(state)
