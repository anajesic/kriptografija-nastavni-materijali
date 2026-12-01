if __name__ == "__main__":
    from pokretanje_sestog_casa import pokreni
    pokreni(__file__)

from potpis_podrska import (
    potpisi, proveri, privatni_ana, javni_ana, javni_drugi)

poruka = "SASTANAK U 8"
potpis = potpisi(poruka, privatni_ana)

print(proveri(poruka, potpis, javni_ana))
print(proveri("SASTANAK U 9", potpis, javni_ana))
print(proveri(poruka, potpis, javni_drugi))

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
