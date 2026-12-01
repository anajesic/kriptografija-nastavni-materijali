# Mini-projekat izrade kriptografskog alata

[Pregled svih materijala](../../README.md) · [Zadaci za učenike](../01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf) · [Rešenja i napomene](resenja_i_napomene_za_nastavnika.pdf) · [Pokretanje programa](../../README.md)

| Obrazac | PDF | Word |
|---|---|---|
| Zapis testiranja | [PDF](../04_Projektni_obrasci/obrazac_testiranja.pdf) | [Word](../04_Projektni_obrasci/obrazac_testiranja.docx) |
| Popunjen primer | [PDF](primer_popunjenog_testiranja.pdf) | [Word](primer_popunjenog_testiranja.docx) |
| Vrednovanje projekta | [PDF](../04_Projektni_obrasci/obrazac_vrednovanja.pdf) | [Word](../04_Projektni_obrasci/obrazac_vrednovanja.docx) |

Učenicima dati [zadaci_za_ucenike.pdf](../01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf), [funkcije.py](../02_Programski_primeri/funkcije.py) i prazan [obrazac_testiranja.pdf](../04_Projektni_obrasci/obrazac_testiranja.pdf) ili njegov DOCX. Svaki učenik piše kod na svom računaru, uz dogovor u paru. Par zajedno predstavlja i brani projekat. Nije potreban meni, grafički interfejs ili mreža.

[projekat.py](../02_Programski_primeri/projekat.py) je primer osnovnog rešenja. Pokrenuti `python projekat.py`. Za svaki od tri testa program pokrenuti ponovo. Uneti izvornu poruku `SASTANAK U OSAM`, ključ pošiljaoca 3, primljeni šifrat i ključ primaoca. Tačan šifrat je `VDVWDQDN X RVDP`.

- Neizmenjeni šifrat i ključ primaoca 3 daju `SASTANAK U OSAM` i `True`.
- Šifrat `ADVWDQDN X RVDP` i ključ 3 daju `XASTANAK U OSAM` i `False`.
- Neizmenjeni šifrat i ključ 4 daju `RZRSZMZJ T NRZL` i `False`.

`python provera_projekta.py` automatski izvršava ova tri testa. [primer_popunjenog_testiranja.pdf](primer_popunjenog_testiranja.pdf) prikazuje sve potrebne ulaze, predviđanja, rezultate i objašnjenja. [obrazac_vrednovanja.pdf](../04_Projektni_obrasci/obrazac_vrednovanja.pdf) daje kriterijume i polja za zajedničke i pojedinačne bodove. Svi obrasci postoje i kao DOCX.

Za dodatni zadatak izabrati jednu od dve varijante. [projekat_provera_unosa.py](../02_Programski_primeri/projekat_provera_unosa.py) odbacuje nedozvoljene znakove i unose ključeva, bez menjanja zapisa poruke. Za ključ pošiljaoca prihvata vrednosti od 1 do 25. [projekat_afina.py](../02_Programski_primeri/projekat_afina.py) povezuje afinu šifru i proveru njenih ključeva. Primer za nju je poruka `MAT`, ključ (5, 8), šifrat `QIZ` i isti ključ za prijem. Očekuju se `MAT` i `True`. Varijanta sa afinom šifrom pretpostavlja dozvoljene znakove i celobrojne parametre. Pomoćne datoteke [afina.py](../02_Programski_primeri/afina.py) i [afina_dodatni.py](../02_Programski_primeri/afina_dodatni.py) iste su kao u trećoj jedinici i nalaze se i ovde da bi se primer pokretao samostalno.

Referentni heš računa se za izvornu poruku i tokom testa ostaje nepromenjen. Podrazumeva se da je dostavljen pouzdanim putem. Nepodudaranje heša samo po sebi ne razlikuje izmenu šifrata od pogrešnog ključa. Osnovno rešenje pretpostavlja dozvoljene ulaze.
