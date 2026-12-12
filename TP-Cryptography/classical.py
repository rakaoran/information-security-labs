"""Classical cipher exercises. These ciphers are educational, not secure."""

from collections import Counter

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def caesar(text: str, shift: int) -> str:
    return "".join(_rotate(ch, shift) for ch in text)


def _rotate(ch: str, shift: int) -> str:
    if ch.upper() not in ALPHABET:
        return ch
    base = ord("A" if ch.isupper() else "a")
    return chr(base + (ord(ch) - base + shift) % 26)


def substitution(text: str, key: str, decrypt: bool = False) -> str:
    key = key.upper()
    if len(key) != 26 or set(key) != set(ALPHABET):
        raise ValueError("key must be a permutation of A-Z")
    source, target = (key, ALPHABET) if decrypt else (ALPHABET, key)
    table = dict(zip(source, target))
    return "".join(table[ch.upper()].lower() if ch.islower() else table[ch] if ch in table else ch for ch in text)


def vigenere(text: str, key: str, decrypt: bool = False) -> str:
    key = key.upper()
    if not key or any(ch not in ALPHABET for ch in key):
        raise ValueError("key must contain letters A-Z")
    result = []
    index = 0
    for ch in text:
        if ch.upper() in ALPHABET:
            shift = ord(key[index % len(key)]) - ord("A")
            result.append(_rotate(ch, -shift if decrypt else shift))
            index += 1
        else:
            result.append(ch)
    return "".join(result)


def frequencies(text: str) -> list[tuple[str, float]]:
    counts = Counter(ch for ch in text.upper() if ch in ALPHABET)
    total = sum(counts.values())
    return [(ch, round(100 * count / total, 2)) for ch, count in counts.most_common()] if total else []


if __name__ == "__main__":
    message = "Meet at the library, 17:00."
    key = "ORANGE"
    encrypted = vigenere(message, key)
    print("Plaintext:", message)
    print("Vigenere:", encrypted)
    print("Recovered:", vigenere(encrypted, key, decrypt=True))
    print("Caesar candidates:")
    for shift in range(26):
        print(f"{shift:2}: {caesar(caesar(message, 11), -shift)}")
