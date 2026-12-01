from hashlib import sha256

def hes(tekst):
    return sha256(tekst.encode("utf-8")).hexdigest()

sacuvana_vrednost = hes("SASTANAK U 8")

poruke = ["SASTANAK U 8", "SASTANAK U 9", "SASTANAK U 8 "]
for poruka in poruke:
    print(repr(poruka), hes(poruka) == sacuvana_vrednost)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
