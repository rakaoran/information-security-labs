p = 5
q = 11
e = 3
c = 23

n = p * q
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
m = pow(c, d, n)
check = pow(m, e, n)

print("n =", n)
print("phi =", phi)
print("public key =", (n, e))
print("private key =", (n, d))
print("message/password =", m)
print("check =", check)
