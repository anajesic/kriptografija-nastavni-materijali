from pathlib import Path
from frekvencijska_analiza import prebroj_slova

with (Path(__file__).resolve().parent / "sifrat.txt").open(encoding="utf-8") as datoteka:
    tekst = datoteka.read()

slova = "".join(znak for znak in tekst if "A" <= znak <= "Z")
for naziv, uzorak in [("Ceo tekst", slova), ("Prvih 100 slova", slova[:100])]:
    brojac = prebroj_slova(uzorak)
    ukupno = sum(brojac.values())
    print(naziv, "- broj slova:", ukupno)
    if ukupno > 0:
        redosled = sorted(sorted(brojac), key=brojac.get, reverse=True)
        for slovo in redosled:
            print(slovo, brojac[slovo], round(100 * brojac[slovo] / ukupno, 2))

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
