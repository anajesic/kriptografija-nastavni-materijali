from hashlib import sha256


def hes(tekst):
    return sha256(tekst.encode("utf-8")).hexdigest()


izvorna = "SASTANAK U 8"
sacuvana_vrednost = hes(izvorna)
primljena = "SASTANAK U 9"

izracunata_vrednost = hes(primljena)
podudaranje = izracunata_vrednost == sacuvana_vrednost
print("Hes vrednosti se podudaraju:", podudaranje)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
