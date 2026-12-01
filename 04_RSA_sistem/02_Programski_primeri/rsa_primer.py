p = 5
q = 11
n = p * q
fi = (p - 1) * (q - 1)
e = 3
d = 27
m = 2

c = pow(m, e, n)
desifrovano = pow(c, d, n)

print("Javni kljuc:", (n, e))
print("Sifrat:", c)
print("Desifrovano:", desifrovano)
print("Poruka je vracena:", desifrovano == m)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
