# Digitalni potpis i sertifikati

[Pregled svih materijala](../../README.md) · [Zadaci za učenike](../01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf) · [Rešenja i napomene](resenja_i_napomene_za_nastavnika.pdf)

## Pokretanje primera

Pre prvog pokretanja pripremiti biblioteku pomoću [PRIPREMI_SESTI_CAS.bat](../02_Programski_primeri/PRIPREMI_SESTI_CAS.bat). Za instaliranje je potreban internet. Sačekati poruku `PRIPREMA JE USPESNA.`, a zatim otvoriti željeni program dvoklikom ili kroz njegov BAT pokretač.

| Program | Očekivani rezultat |
|---|---|
| [potpis_primer.py](../02_Programski_primeri/potpis_primer.py) | `True`, `False`, `False`, u tri reda. |
| [potpis_dodatni.py](../02_Programski_primeri/potpis_dodatni.py) | `True`, `False`, u dva reda. |
| [prikaz_sertifikata.py](../02_Programski_primeri/prikaz_sertifikata.py) | Podaci o Aninom nastavnom sertifikatu. |

Za ove programe nije potreban unos. U prvom primeru isti potpis proverava se uz izvornu poruku, izmenjenu poruku i drugi javni ključ. U dodatnom primeru izmenjena poruka potpisuje se novim potpisom.

U [potpis_podrska.py](../02_Programski_primeri/potpis_podrska.py) nalaze se učitavanje ključeva i funkcije `potpisi` i `proveri`. Učenici pišu pozive tih funkcija. Za zadatak 3 dati `potpis_podrska.py`, `ana_privatni.pem`, `ana_javni.pem` i `drugi_javni.pem`. Datoteke i učenički program (npr. `moj_potpis.py`) sačuvati u `02_Programski_primeri`. RSA-PSS realizuje biblioteka `cryptography`. Pomoćni modul [pokretanje_sestog_casa.py](../02_Programski_primeri/pokretanje_sestog_casa.py) bira pripremljeno Python okruženje i zadržava ispis. Obe datoteke sačuvati uz primere.

Potrebni su Python 3.12 i `cryptography==50.0.0`. [Opšte uputstvo](../../README.md) objašnjava pokretanje iz IDLE-a i terminala i ponovnu pripremu okruženja ako se paket premesti.

U PowerShell-u preći u `02_Programski_primeri` i učenički program pokrenuti komandom:

```powershell
.\.venv_sesti_cas\Scripts\python.exe .\moj_potpis.py
```

Ako se koristi IDLE, pokrenuti ga iz istog pripremljenog okruženja.

## Ključevi i sertifikati

Priloženi su Anin privatni i javni ključ, drugi par ključeva, Anin sertifikat i sertifikat nastavnog izdavaoca. Ove datoteke pripremljene su za vežbu i koriste se zajedno.

Anin sertifikat ima serijski broj 11001 i RSA javni ključ od 2048 bita. Period važenja je od 16. novembra 2026. u 00.00 UTC do 16. novembra 2027. u 00.00 UTC. Program za prikaz samo čita podatke; ne proverava valjanost sertifikata, lanac poverenja ili opoziv.

Privatni ključevi i izdavalac dostupni su isključivo radi nastavnog primera. Ne koristiti ih za stvarnu zaštitu podataka.

## Nova priprema za nastavnika

[priprema_nastavnik.py](../02_Programski_primeri/priprema_nastavnik.py) generiše šest međusobno usklađenih PEM datoteka. Za korišćenje priloženih primera nova priprema nije potrebna. Pokretanje u postojećem folderu daje poruku `Datoteke vec postoje. Priprema nije ponovljena.`, kojom se sprečava prepisivanje ključeva i sertifikata.

Za novu pripremu kopirati samo taj program u prazan folder i pokrenuti ga Pythonom u kojem je instalirana biblioteka `cryptography`. Na Windowsu se iz foldera 02_Programski_primeri može upotrebiti već pripremljeno okruženje:

```text
mkdir nova_priprema
copy priprema_nastavnik.py nova_priprema
.venv_sesti_cas\Scripts\python.exe nova_priprema\priprema_nastavnik.py
```

Za kasniju realizaciju pre pokretanja prilagoditi datume `pocetak` i `kraj`. Nove PEM datoteke koristiti kao celinu, uz odgovarajući privatni i javni ključ.

## Dokumentacija biblioteke

[RSA u dokumentaciji biblioteke cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/rsa/).
