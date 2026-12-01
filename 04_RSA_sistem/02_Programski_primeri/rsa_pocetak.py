n = 55
e = 3
d = 27
m = 2

# Dopuniti izraze za sifrovanje i desifrovanje.
c = ...
desifrovano = ...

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
