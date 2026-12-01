"""Pokretanje primera u pripremljenom okruzenju sestog casa."""
import os
from pathlib import Path
import subprocess
import sys


def pokreni(ime_datoteke):
    program = Path(ime_datoteke).resolve()
    oznaka = "KRIPTO_SESTI_UNUTRA"
    if os.environ.get(oznaka) == str(program):
        return

    okruzenje = program.parent / ".venv_sesti_cas"
    python = okruzenje / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file():
        python = Path(sys.executable)

    promenljive = os.environ.copy()
    promenljive[oznaka] = str(program)
    promenljive["KRIPTO_POKRETAC"] = "1"
    promenljive["PYTHONIOENCODING"] = "utf-8"
    status = 1
    try:
        rezultat = subprocess.run(
            [str(python), str(program)] + sys.argv[1:],
            env=promenljive, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding="utf-8", errors="replace")
        print(rezultat.stdout, end="")
        status = rezultat.returncode
        if status and "cryptography" in rezultat.stdout:
            print("\nPokreni PRIPREMI_SESTI_CAS.bat u folderu sestog casa.")
    except OSError as greska:
        print("Program nije pokrenut:", greska)
    except KeyboardInterrupt:
        print("\nPokretanje je prekinuto.")
        status = 130
    finally:
        if os.environ.get("KRIPTO_POKRETAC") != "1":
            try:
                input("\nPritisni Enter za zatvaranje...")
            except (EOFError, OSError):
                pass
    raise SystemExit(status)
