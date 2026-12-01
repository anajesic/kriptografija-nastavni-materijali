# 6. Digitalni potpis i sertifikati

[Pregled svih materijala](../README.md)

Učenici proveravaju digitalni potpis i čitaju podatke nastavnog sertifikata.

[Uputstvo u PDF formatu](00_Uputstvo_za_koriscenje.pdf)

## 1. Nastavni zadatak

Otvoriti 01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf. Za zadatak 3 dati `potpis_podrska.py`, `ana_privatni.pem`, `ana_javni.pem` i `drugi_javni.pem`. Datoteke i učenički program (npr. `moj_potpis.py`) sačuvati u `02_Programski_primeri`.

## 2. Priprema biblioteke

Pre prvog pokretanja otvoriti PRIPREMI_SESTI_CAS.bat, uz pristup internetu. Sačekati poruku PRIPREMA JE USPESNA. Za novu kopiju paketa u drugom folderu ponoviti pripremu.

U PowerShell-u preći u `02_Programski_primeri` i učenički program pokrenuti komandom:

```powershell
.\.venv_sesti_cas\Scripts\python.exe .\moj_potpis.py
```

Ako se koristi IDLE, pokrenuti ga iz istog pripremljenog okruženja.

## 3. Programski primer

Za proveru programskog rešenja otvoriti POKRENI_POTPIS_PRIMER.bat u ovom folderu. Pokretač izvršava potpis_primer.py iz podfoldera 02_Programski_primeri. Posle pregleda rezultata zatvoriti prozor dugmetom X.

## 4. Ulazni podaci i očekivani rezultat

Za osnovni primer nije potreban unos.

Očekivani prikaz ili izdvojeni redovi ispisa:

```text
True
False
False
```

## 5. Rešenja i dodatni primeri

Otvoriti 03_Resenja_i_napomene/resenja_i_napomene_za_nastavnika.pdf. Detalji o datotekama i dodatnim zadacima nalaze se u README.md u istom podfolderu. potpis_dodatni.py daje True, False. prikaz_sertifikata.py ispisuje podatke sertifikata. priprema_nastavnik.py je nastavnički program za generisanje novih ključeva; priloženi ključevi već su pripremljeni.

## Datoteke

- [Nastavni listić](01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf)
- [Programski primeri](02_Programski_primeri/)
- [Rešenja i napomene](03_Resenja_i_napomene/)
- [Detaljno uputstvo za nastavnika](03_Resenja_i_napomene/README.md)

Programe i pripadajuće datoteke sačuvati zajedno u podfolderu 02_Programski_primeri.
Datoteka priprema_nastavnik.py služi generisanju novih nastavnih ključeva. Postojeće datoteke već su pripremljene; pri pokretanju u postojećem folderu očekuje se poruka Datoteke vec postoje. Priprema nije ponovljena.
