# Classical cryptography lab

Run `python3 classical.py`. The module implements Caesar shifts, a validated monoalphabetic substitution, Vigenère with punctuation preserved, and letter frequencies. Try encrypting a sentence with each cipher and recovering it with the inverse operation. Caesar has only 26 possible shifts, so the demo prints every candidate. Substitution preserves the frequency distribution of letters; Vigenère spreads it across key positions. Neither is suitable for protecting real data.

Example substitution key: `QWERTYUIOPASDFGHJKLZXCVBNM` (A maps to Q, B to W, and so on).
