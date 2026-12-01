from funkcije import sifruj, desifruj, hes

poruka = input("Izvorna poruka (A-Z i razmaci): ")
kljuc_slanja = int(input("Kljuc posiljaoca: "))

referentni_hes = hes(poruka)
sifrat = sifruj(poruka, kljuc_slanja)
print("Sifrat za slanje:", sifrat)

primljeni_sifrat = input("Primljeni sifrat: ")
kljuc_prijema = int(input("Kljuc primaoca: "))

dobijena = desifruj(primljeni_sifrat, kljuc_prijema)
print("Desifrovana poruka:", dobijena)
podudaranje = hes(dobijena) == referentni_hes
print("Hes vrednosti se podudaraju:", podudaranje)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
