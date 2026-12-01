from math import gcd

p = 5
q = 11
n = p * q
fi = (p - 1) * (q - 1)
e = 3
d = 27

print("Provera e:", gcd(e, fi) == 1)
print("Provera d:", (e * d) % fi == 1)
for m in [2, 7, 12]:
    c = pow(m, e, n)
    desifrovano = pow(c, d, n)
    print(m, c, desifrovano, desifrovano == m)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
