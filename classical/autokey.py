"""Autokey Cipher."""

from __future__ import annotations

from core.alphabet_mapping import ALPHABETS


def _normalize(text: str) -> str:
    return "".join(ch.lower() for ch in text if ch.isalpha())


def autokey_encrypt(text: str, key: str, alphabet: str = "Z26", trace: bool = False) -> str:
    alphabet_letters = ALPHABETS[alphabet]
    key_letters = _normalize(key)
    if not key_letters:
        raise ValueError("Khóa Autokey không được rỗng")
    plain_chars = []
    stream = list(key_letters)
    res = []
    for ch in text:
        lower = ch.lower()
        if lower in alphabet_letters:
            plain_index = alphabet_letters.index(lower)
            if len(plain_chars) < len(key_letters):
                key_char = key_letters[len(plain_chars)]
            else:
                key_char = plain_chars[len(plain_chars) - len(key_letters)]
            key_index = alphabet_letters.index(key_char)
            cipher_index = (plain_index + key_index) % len(alphabet_letters)
            out = alphabet_letters[cipher_index]
            res.append(out.upper() if ch.isupper() else out)
            plain_chars.append(lower)
        else:
            res.append(ch)
    if trace:
        print(f"Autokey encrypt text={text} key={key}")
    return "".join(res)


def autokey_decrypt(text: str, key: str, alphabet: str = "Z26", trace: bool = False) -> str:
    alphabet_letters = ALPHABETS[alphabet]
    key_letters = _normalize(key)
    if not key_letters:
        raise ValueError("Khóa Autokey không được rỗng")
    plain_chars = []
    res = []
    for ch in text:
        lower = ch.lower()
        if lower in alphabet_letters:
            if len(plain_chars) < len(key_letters):
                key_char = key_letters[len(plain_chars)]
            else:
                key_char = plain_chars[len(plain_chars) - len(key_letters)]
            key_index = alphabet_letters.index(key_char)
            cipher_index = alphabet_letters.index(lower)
            plain_index = (cipher_index - key_index) % len(alphabet_letters)
            out = alphabet_letters[plain_index]
            res.append(out.upper() if ch.isupper() else out)
            plain_chars.append(out.lower())
        else:
            res.append(ch)
    if trace:
        print(f"Autokey decrypt text={text} key={key}")
    return "".join(res)
