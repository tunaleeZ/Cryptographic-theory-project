"""Vigenere Cipher trên Z26 với khóa tuần hoàn."""

from __future__ import annotations

from core.alphabet_mapping import ALPHABETS


def _normalize(text: str) -> str:
    return "".join(ch.lower() for ch in text if ch.isalpha())


def vigenere_encrypt(text: str, key: str, alphabet: str = "Z26", trace: bool = False) -> str:
    alphabet_letters = ALPHABETS[alphabet]
    key_letters = _normalize(key)
    if not key_letters:
        raise ValueError("Khóa Vigenere không được rỗng")
    res = []
    j = 0
    for ch in text:
        lower = ch.lower()
        if lower in alphabet_letters:
            plain_index = alphabet_letters.index(lower)
            key_index = alphabet_letters.index(key_letters[j % len(key_letters)])
            cipher_index = (plain_index + key_index) % len(alphabet_letters)
            out = alphabet_letters[cipher_index]
            res.append(out.upper() if ch.isupper() else out)
            j += 1
        else:
            res.append(ch)
    if trace:
        print(f"Vigenere encrypt text={text} key={key}")
    return "".join(res)


def vigenere_decrypt(text: str, key: str, alphabet: str = "Z26", trace: bool = False) -> str:
    alphabet_letters = ALPHABETS[alphabet]
    key_letters = _normalize(key)
    if not key_letters:
        raise ValueError("Khóa Vigenere không được rỗng")
    res = []
    j = 0
    for ch in text:
        lower = ch.lower()
        if lower in alphabet_letters:
            cipher_index = alphabet_letters.index(lower)
            key_index = alphabet_letters.index(key_letters[j % len(key_letters)])
            plain_index = (cipher_index - key_index) % len(alphabet_letters)
            out = alphabet_letters[plain_index]
            res.append(out.upper() if ch.isupper() else out)
            j += 1
        else:
            res.append(ch)
    if trace:
        print(f"Vigenere decrypt text={text} key={key}")
    return "".join(res)
