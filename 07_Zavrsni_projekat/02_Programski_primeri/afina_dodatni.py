from afina import dozvoljen_kljuc


def modularni_inverz(a):
    for u in range(1, 26):
        if (a * u) % 26 == 1:
            return u


def desifruj_afino(sifrat, a, b):
    u = modularni_inverz(a)
    rezultat = ""
    for znak in sifrat:
        if znak == " ":
            rezultat += znak
        else:
            y = ord(znak) - ord("A")
            x = (u * (y - b)) % 26
            rezultat += chr(ord("A") + x)
    return rezultat


if __name__ == "__main__":
    sifrat = input("Sifrat (A-Z i razmaci): ")
    a = int(input("a: "))
    b = int(input("b: "))
    if dozvoljen_kljuc(a, b):
        print("Poruka:", desifruj_afino(sifrat, a, b))
    else:
        print("Nedozvoljen kljuc.")

    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
