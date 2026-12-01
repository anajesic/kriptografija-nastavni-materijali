from math import gcd


def dozvoljen_kljuc(a, b):
    return 0 <= a < 26 and 0 <= b < 26 and gcd(a, 26) == 1


def sifruj_afino(poruka, a, b):
    rezultat = ""
    for znak in poruka:
        if znak == " ":
            rezultat += znak
        else:
            x = ord(znak) - ord("A")
            y = (a * x + b) % 26
            rezultat += chr(ord("A") + y)
    return rezultat


if __name__ == "__main__":
    poruka = input("Poruka (A-Z i razmaci): ")
    a = int(input("a: "))
    b = int(input("b: "))
    if dozvoljen_kljuc(a, b):
        print("Sifrat:", sifruj_afino(poruka, a, b))
    else:
        print("Nedozvoljen kljuc.")

    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
