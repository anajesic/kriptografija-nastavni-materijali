from pathlib import Path
from cezar import desifruj

sifrat = "SRUXND MH VDNULYHQD"
# Napisati petlju za proveru svih pomeranja.

with (Path(__file__).resolve().parent / "sifrat.txt").open(encoding="utf-8") as datoteka:
    tekst = datoteka.read()

# Napisati funkciju prebroj_slova i prikaz rezultata.

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
