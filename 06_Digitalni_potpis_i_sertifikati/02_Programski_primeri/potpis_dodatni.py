if __name__ == "__main__":
    from pokretanje_sestog_casa import pokreni
    pokreni(__file__)

from potpis_podrska import potpisi, proveri, privatni_ana, javni_ana

izmenjena = "SASTANAK U 9"
novi_potpis = potpisi(izmenjena, privatni_ana)
print(proveri(izmenjena, novi_potpis, javni_ana))
print(proveri("SASTANAK U 8", novi_potpis, javni_ana))

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
