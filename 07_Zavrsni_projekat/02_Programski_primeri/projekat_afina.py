from afina import dozvoljen_kljuc, sifruj_afino
from afina_dodatni import desifruj_afino
from funkcije import hes


def glavni():
    poruka = input("Izvorna poruka (A-Z i razmaci): ")
    a = int(input("a posiljaoca: "))
    b = int(input("b posiljaoca: "))
    if not dozvoljen_kljuc(a, b):
        print("Nedozvoljen kljuc posiljaoca.")
        return

    referentni_hes = hes(poruka)
    print("Sifrat za slanje:", sifruj_afino(poruka, a, b))
    primljeni_sifrat = input("Primljeni sifrat: ")
    a_prijema = int(input("a primaoca: "))
    b_prijema = int(input("b primaoca: "))
    if not dozvoljen_kljuc(a_prijema, b_prijema):
        print("Nedozvoljen kljuc primaoca.")
        return
    dobijena = desifruj_afino(primljeni_sifrat, a_prijema, b_prijema)
    print("Desifrovana poruka:", dobijena)
    print("Hes vrednosti se podudaraju:", hes(dobijena) == referentni_hes)


if __name__ == "__main__":
    glavni()

    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
