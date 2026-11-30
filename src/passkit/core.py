from __future__ import annotations

import math
import secrets
import string

COMMON = {
    "password", "123456", "12345678", "123456789", "qwerty", "abc123", "letmein", "welcome",
    "admin", "iloveyou", "monkey", "dragon", "111111", "passw0rd", "sifre", "parola",
}
SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl", "zxcvbnm"]


def _pool_size(pw: str) -> int:
    size = 0
    if any(c.islower() for c in pw): size += 26
    if any(c.isupper() for c in pw): size += 26
    if any(c.isdigit() for c in pw): size += 10
    if any(not c.isalnum() for c in pw): size += 32
    return size


def entropy_bits(pw: str) -> float:
    """Rough upper-bound estimate: length * log2(character pool)."""
    pool = _pool_size(pw)
    return len(pw) * math.log2(pool) if pool else 0.0


def check(pw: str) -> dict:
    issues = []
    low = pw.lower()
    if len(pw) < 12:
        issues.append("shorter than 12 characters")
    if low in COMMON:
        issues.append("is a very common password")
    if len(set(pw)) <= max(2, len(pw) // 4):
        issues.append("uses very few distinct characters")
    for seq in SEQUENCES:
        for i in range(len(seq) - 3):
            part = seq[i:i + 4]
            if part in low or part[::-1] in low:
                issues.append("contains a keyboard/alphabet/number sequence")
                break
        else:
            continue
        break
    bits = entropy_bits(pw)
    if issues or bits < 50:
        rating = "weak"
    elif bits < 70:
        rating = "fair"
    else:
        rating = "strong"
    return {"rating": rating, "entropy_bits": round(bits, 1), "issues": issues}


def generate(length: int = 20, symbols: bool = True) -> str:
    if length < 8:
        raise ValueError("length must be at least 8")
    alphabet = string.ascii_letters + string.digits + (string.punctuation if symbols else "")
    while True:
        pw = "".join(secrets.choice(alphabet) for _ in range(length))
        if (any(c.islower() for c in pw) and any(c.isupper() for c in pw)
                and any(c.isdigit() for c in pw)
                and (not symbols or any(c in string.punctuation for c in pw))):
            return pw
