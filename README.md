# Uputstvo za korišćenje materijala

**Ana Ješić**

Prateći materijali uz master rad *Razvoj nastavnog modula iz osnova kriptografije za nastavu programiranja u srednjoj školi*.

Na računaru najpre otvoriti [Uputstvo za korišćenje materijala u PDF formatu](00_Uputstvo_za_koriscenje_materijala.pdf). Na GitHub-u koristiti sledeći pregled i uputstva pojedinačnih nastavnih jedinica.

## Redosled korišćenja

1. Raspakovati ceo paket. Za čitanje PDF dokumenata koristiti PDF čitač; za izvršavanje programa potreban je Python 3.12.
2. Pre prvog časa sprovesti početnu proveru iz foldera 08_Provere_znanja_i_obrasci, prema njegovom uputstvu.
3. Izabrati nastavnu jedinicu prema njenom broju i pročitati njeno uputstvo.
4. Učenicima dati nastavni listić i samo početne datoteke navedene uz zadatak.
5. Za šesti čas prvo pripremiti biblioteku, kako je navedeno u njegovom uputstvu.
6. Za proveru programskog primera koristiti pokretač iz foldera nastavne jedinice. Ulazi i očekivani rezultati dati su u njenom uputstvu.
7. Rešenja, popunjene primere i napomene koristiti pri pripremi časa i proveri učeničkog rada. Nakon modula sprovesti završnu proveru.

## Raspored materijala

Folderi 01-07 obuhvataju nastavne jedinice. Folder 08 sadrži provere znanja i obrasce za praćenje.

| Oznaka foldera | Sadržaj | Materijali |
|---|---|---|
| 1. | Tajnost poruke i Cezarova šifra | [Otvoriti folder](01_Cezarova_sifra/) |
| 2. | Frekvencijska analiza i slabosti jednostavnih šifara | [Otvoriti folder](02_Frekvencijska_analiza/) |
| 3. | Afina šifra i modularna aritmetika | [Otvoriti folder](03_Afina_sifra/) |
| 4. | Od problema razmene ključa do RSA sistema | [Otvoriti folder](04_RSA_sistem/) |
| 5. | Heš funkcije, integritet podataka i lozinke | [Otvoriti folder](05_Hes_funkcije/) |
| 6. | Digitalni potpis i sertifikati | [Otvoriti folder](06_Digitalni_potpis_i_sertifikati/) |
| 7. | Mini-projekat izrade kriptografskog alata | [Otvoriti folder](07_Zavrsni_projekat/) |
| 8. | Provere znanja i obrasci za praćenje | [Otvoriti folder](08_Provere_znanja_i_obrasci/) |

## Značenje podfoldera

- **01_Zadaci_za_ucenike** sadrži listić namenjen učenicima.
- **02_Programski_primeri** sadrži Python programe, pokretače i pripadajuće datoteke.
- **03_Resenja_i_napomene** sadrži nastavničko rešenje i detaljne napomene.
- **04_Projektni_obrasci**, u završnom projektu, sadrži prazan obrazac testiranja i obrazac vrednovanja. Popunjen primer nalazi se uz nastavničko rešenje.

## Priprema šestog časa

U folderu [06_Digitalni_potpis_i_sertifikati](06_Digitalni_potpis_i_sertifikati/) prvo pokrenuti [PRIPREMI_SESTI_CAS.bat](06_Digitalni_potpis_i_sertifikati/PRIPREMI_SESTI_CAS.bat). Za pripremu biblioteke potreban je internet. Sačekati `PRIPREMA JE USPESNA.`, pa pokrenuti [POKRENI_POTPIS_PRIMER.bat](06_Digitalni_potpis_i_sertifikati/POKRENI_POTPIS_PRIMER.bat).

Okruženje se priprema za folder u kojem će se primeri koristiti. Za novu kopiju paketa u drugom folderu ponoviti pripremu. Priloženi ključevi i sertifikati već su pripremljeni za vežbu.

## Provere znanja i praćenje

Pre početka modula koristiti početnu proveru iz [08_Provere_znanja_i_obrasci/01_Provere_znanja](08_Provere_znanja_i_obrasci/01_Provere_znanja/), a završnu po okončanju modula. Za obe je predviđeno približno deset minuta, izvan vremena namenjenog nastavnim jedinicama. Rešenja i bodovanje nalaze se u podfolderu za nastavnika, a zapisi i upitnik u podfolderu za praćenje.

Nastavnik dodeljuje učeniku kratku šifru, na primer U01. Istu šifru koristiti na obe provere i u zbirnom zapisu. Nastavnički zapis popunjavati nakon časa, a upitnik za učenike nakon modula.

## Pokretanje iz IDLE-a i terminala

U IDLE-u otvoriti željeni `.py` fajl preko File / Open i pritisnuti F5. Pri radu iz terminala preći u podfolder sa programima, na primer:

```text
cd 01_Cezarova_sifra/02_Programski_primeri
python cezar.py
```

Biblioteka za šesti čas navedena je u [requirements.txt](06_Digitalni_potpis_i_sertifikati/02_Programski_primeri/requirements.txt). Za učenički program šestog časa koristiti interpreter naveden u [uputstvu te jedinice](06_Digitalni_potpis_i_sertifikati/README.md). Ako se koristi drugo Python okruženje, instalirati biblioteku u njega komandom `python -m pip install -r requirements.txt`, iz podfoldera sa programima šestog časa.

Programi su provereni uz Python 3.12.14 i cryptography 50.0.0. Pomoćni moduli ostaju uz programe koji ih koriste.

## Preuzimanje i dokumenti

Na GitHub-u preuzeti ceo paket preko Code / Download ZIP. Nastavni listići i rešenja izdvojeni su iz master rada i zadržavaju njegovu numeraciju stranica i odeljaka. Obrasci postoje u PDF i izmenjivom Word formatu.

Cezarova i afina šifra i RSA sa malim brojevima služe nastavnim primerima. Priloženi ključevi i sertifikati koriste se isključivo u vežbama.
