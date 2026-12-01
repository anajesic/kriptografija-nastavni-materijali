from pathlib import Path
from cezar import desifruj


def proveri_kljuceve(sifrat):
    for kljuc in range(26):
        print(kljuc, desifruj(sifrat, kljuc))


def prebroj_slova(tekst):
    brojac = {}
    for znak in tekst:
        if "A" <= znak <= "Z":
            if znak not in brojac:
                brojac[znak] = 0
            brojac[znak] += 1
    return brojac


if __name__ == "__main__":
    print("Provera kljuceva Cezarove sifre:")
    proveri_kljuceve("SRUXND MH VDNULYHQD")
    with (Path(__file__).resolve().parent / "sifrat.txt").open(encoding="utf-8") as datoteka:
        tekst = datoteka.read()
    brojac = prebroj_slova(tekst)
    print("\nUkoliko su brojevi jednaki, redosled je abecedni.")
    slova = sorted(brojac)
    for slovo in sorted(slova, key=brojac.get, reverse=True):
        print(slovo, brojac[slovo])

    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
