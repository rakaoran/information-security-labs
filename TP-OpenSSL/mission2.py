import hashlib
import os
from collections import Counter
from pathlib import Path

from PIL import Image
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

w = 432
h = 475
password = b"12"
data = Path("classified.enc").read_bytes()
signature = data[:8]
salt = data[8:16]
ciphertext = data[16:]


def get_key_iv(my_salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=48,
        salt=my_salt,
        iterations=10000,
    )
    value = kdf.derive(password)
    return value[:32], value[32:]


def make_pattern(content, name):
    blocks = [content[i:i + 16] for i in range(0, len(content), 16)]
    pixels = bytearray()
    for block in blocks[:w * h // 16]:
        color = hashlib.sha256(block).digest()[0]
        pixels.extend([color] * 16)
    Image.frombytes("L", (w, h), bytes(pixels)).save(name)


def stats(content):
    blocks = [content[i:i + 16] for i in range(0, len(content), 16)]
    counts = Counter(blocks)
    repeats = sum(x - 1 for x in counts.values())
    return len(blocks), len(counts), repeats


make_pattern(ciphertext, "pattern_ecb.png")

key, iv = get_key_iv(salt)
decryptor = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
padded = decryptor.update(ciphertext) + decryptor.finalize()
unpadder = padding.PKCS7(128).unpadder()
raw = unpadder.update(padded) + unpadder.finalize()
Path("recovered.raw").write_bytes(raw)
Image.frombytes("L", (w, h), raw).save("recovered.png")

cbc_salt = os.urandom(8)
cbc_key, cbc_iv = get_key_iv(cbc_salt)
padder = padding.PKCS7(128).padder()
cbc_padded = padder.update(raw) + padder.finalize()
encryptor = Cipher(algorithms.AES(cbc_key), modes.CBC(cbc_iv)).encryptor()
cbc_ciphertext = encryptor.update(cbc_padded) + encryptor.finalize()
Path("classified_cbc.enc").write_bytes(b"Salted__" + cbc_salt + cbc_ciphertext)
make_pattern(cbc_ciphertext, "pattern_cbc.png")

print("signature:", signature)
print("salt:", salt.hex())
print("skip first 16 bytes")
print("file size:", len(data))
print("ecb blocks, unique, repeats:", stats(ciphertext))
print("cbc blocks, unique, repeats:", stats(cbc_ciphertext))
print("recovered size:", len(raw))
