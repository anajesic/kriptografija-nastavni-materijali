def sifruj(poruka, pomeraj):
    rezultat = ""
    for znak in poruka:
        if znak == " ":
            rezultat += znak
        else:
            x = ord(znak) - ord("A")
            y = (x + pomeraj) % 26
            rezultat += chr(ord("A") + y)
    return rezultat


def desifruj(poruka, pomeraj):
    return sifruj(poruka, -pomeraj)


if __name__ == "__main__":
    poruka = input("Poruka (A-Z i razmaci): ")
    pomeraj = int(input("Kljuc: "))
    sifrat = sifruj(poruka, pomeraj)
    print("Sifrat:", sifrat)

    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
