from hashlib import sha256


def hes(tekst):
    return sha256(tekst.encode("utf-8")).hexdigest()


sacuvana_vrednost = hes("Skola!2026")
for unos in ["Skola!2026", "skola!2026"]:
    print(unos, hes(unos) == sacuvana_vrednost)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
