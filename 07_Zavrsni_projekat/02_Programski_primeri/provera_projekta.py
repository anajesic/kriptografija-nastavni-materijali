"""Automatski izvrsava tri primera iz master rada kroz projekat.py."""
from pathlib import Path
import subprocess
import sys

osnova = Path(__file__).resolve().parent
slucajevi = [
    ("Pravilan prenos", "VDVWDQDN X RVDP", 3, "SASTANAK U OSAM", True),
    ("Izmena sifrata", "ADVWDQDN X RVDP", 3, "XASTANAK U OSAM", False),
    ("Pogresan kljuc", "VDVWDQDN X RVDP", 4, "RZRSZMZJ T NRZL", False),
]
for naziv, primljeni, kljuc, tekst, rezultat in slucajevi:
    ulazi = f"SASTANAK U OSAM\n3\n{primljeni}\n{kljuc}\n"
    r = subprocess.run([sys.executable, str(osnova / "projekat.py")],
                       input=ulazi, capture_output=True, text=True, check=True)
    assert "Sifrat za slanje: VDVWDQDN X RVDP" in r.stdout
    assert "Desifrovana poruka: " + tekst in r.stdout
    assert "Hes vrednosti se podudaraju: " + str(rezultat) in r.stdout
    print(naziv + ":", tekst, rezultat)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
