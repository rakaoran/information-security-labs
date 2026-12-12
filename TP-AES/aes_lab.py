"""AES known-answer check and a deliberately weak byte-cipher attack."""

import subprocess


def multiply(a: int, b: int) -> int:
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        a = (a << 1) ^ (0x11B if a & 0x80 else 0)
        b >>= 1
    return result & 255


def sbox(byte: int) -> int:
    inverse = next((x for x in range(1, 256) if multiply(byte, x) == 1), 0)
    return (inverse ^ ((inverse << 1) | (inverse >> 7)) ^
            ((inverse << 2) | (inverse >> 6)) ^
            ((inverse << 3) | (inverse >> 5)) ^
            ((inverse << 4) | (inverse >> 4)) ^ 0x63) & 255


SBOX = bytes(sbox(i) for i in range(256))


def weak_encrypt(plain: int, keys: tuple[int, int, int]) -> int:
    a, b, c = keys
    return SBOX[SBOX[plain ^ a] ^ b] ^ c


def recover_keys(pairs: list[tuple[int, int]]) -> list[tuple[int, int, int]]:
    """Two key bytes are guessed; the first pair determines the third."""
    if not pairs:
        raise ValueError("at least one pair is needed")
    plain, cipher = pairs[0]
    found = []
    for a in range(256):
        for b in range(256):
            c = SBOX[SBOX[plain ^ a] ^ b] ^ cipher
            keys = a, b, c
            if all(weak_encrypt(p, keys) == value for p, value in pairs):
                found.append(keys)
    return found


def aes_ecb_decrypt(key: bytes, block: bytes) -> bytes:
    if len(key) != 16 or len(block) != 16:
        raise ValueError("AES-128 and one 16-byte block required")
    process = subprocess.run(
        ["openssl", "enc", "-aes-128-ecb", "-d", "-nopad", "-K", key.hex()],
        input=block, capture_output=True, check=True,
    )
    return process.stdout


if __name__ == "__main__":
    # NIST SP 800-38A, AES-128 ECB known-answer vector.
    key = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    ciphertext = bytes.fromhex("3ad77bb40d7a3660a89ecaf32466ef97")
    plaintext = aes_ecb_decrypt(key, ciphertext)
    assert plaintext.hex() == "6bc1bee22e409f96e93d7e117393172a"
    print("AES known-answer plaintext:", plaintext.hex())

    secret = (0x17, 0xA9, 0x3C)
    pairs = [(p, weak_encrypt(p, secret)) for p in range(8)]
    candidates = recover_keys(pairs)
    print("Weak cipher candidate keys:", len(candidates))
    print("Original key recovered:", secret in candidates)
