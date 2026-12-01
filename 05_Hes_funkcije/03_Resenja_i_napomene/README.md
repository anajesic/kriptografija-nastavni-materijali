# Heš funkcije, integritet podataka i lozinke

[Pregled svih materijala](../../README.md) · [Zadaci za učenike](../01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf) · [Rešenja i napomene](resenja_i_napomene_za_nastavnika.pdf) · [Pokretanje programa](../../README.md)

Uz listić dati `hes_uvod.py` za zadatak 2. Pokrenuti `python hes_uvod.py`. Za istu poruku ponavlja se ista heš vrednost sa 64 heksadekadna znaka. Za poređenje koristiti poruke `"SASTANAK U 8"`, `"SASTANAK U 9"` i `"SASTANAK U 8 "` (jedan razmak na kraju). U tim primerima heš vrednosti se razlikuju, a dužina zapisa ostaje 64.

Za `hes_uvod.py` očekuje se ispis:

```text
ce2514528317f9e371746f85780f1cad06b587c8ba03d1200ccbc0c131490148
64
```

Za zadatak 3 učenici pišu svoj program, a `integritet.py` koriste za proveru posle rada. `python integritet.py` daje `False`, jer se poredi izmenjena poruka sa pouzdano sačuvanim hešom izvornika. `hes_dodatni.py` je rešenje dodatnog zadatka i proverava iste tri poruke. Očekuju se redom `True`, `False`, `False`. Prikaz `repr` omogućava da se vidi razmak. Ne primenjivati `strip()` ili `upper()` pre heširanja.

U zadatku 4 nastavnik prikazuje `lozinka_demo.py`. `python lozinka_demo.py` daje `True` za `Skola!2026` i `False` za `skola!2026`. Koristi se izmišljena lozinka. SHA-256 bez namenskog postupka za lozinke, slučajne soli i podesive računske zahtevnosti nije bezbedno rešenje za stvarne naloge.
