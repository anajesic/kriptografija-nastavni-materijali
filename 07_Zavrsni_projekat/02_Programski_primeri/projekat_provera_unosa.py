from funkcije import sifruj, desifruj, hes


def dozvoljena_poruka(tekst):
    return (any("A" <= znak <= "Z" for znak in tekst)
            and all("A" <= znak <= "Z" or znak == " " for znak in tekst))


def glavni():
    poruka = input("Izvorna poruka (A-Z i razmaci): ")
    if not dozvoljena_poruka(poruka):
        print("Nedozvoljena poruka.")
        return
    try:
        kljuc_slanja = int(input("Kljuc posiljaoca (1-25): "))
    except ValueError:
        print("Kljuc mora biti ceo broj.")
        return
    if not 1 <= kljuc_slanja <= 25:
        print("Kljuc posiljaoca mora biti od 1 do 25.")
        return

    referentni_hes = hes(poruka)
    print("Sifrat za slanje:", sifruj(poruka, kljuc_slanja))
    primljeni_sifrat = input("Primljeni sifrat: ")
    if not dozvoljena_poruka(primljeni_sifrat):
        print("Nedozvoljen sifrat.")
        return
    try:
        kljuc_prijema = int(input("Kljuc primaoca: "))
    except ValueError:
        print("Kljuc mora biti ceo broj.")
        return
    dobijena = desifruj(primljeni_sifrat, kljuc_prijema)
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
