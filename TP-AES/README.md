# AES and diffusion lab

Run `python3 aes_lab.py` (requires OpenSSL on `PATH`). The first experiment decrypts a published AES-128 test vector and asserts the expected plaintext. ECB is used only for this single-block known-answer check; it should not be used as a general message encryption mode.

The second experiment models a deliberately weak construction, `S(S(p XOR k0) XOR k1) XOR k2`, using the AES S-box. Each byte is independent. Given plaintext/ciphertext pairs, the program tries 65,536 choices for `(k0, k1)`, computes `k2` from the first pair, and filters with the remaining pairs. This works because there is no mixing between byte positions. Full AES mixes bytes across rows and columns, so this bytewise attack does not apply to it.
