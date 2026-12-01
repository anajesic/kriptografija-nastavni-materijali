# Frekvencijska analiza i slabosti jednostavnih šifara

[Pregled svih materijala](../../README.md) · [Zadaci za učenike](../01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf) · [Rešenja i napomene](resenja_i_napomene_za_nastavnika.pdf) · [Pokretanje programa](../../README.md)

Za učenike pripremiti [zadaci_za_ucenike.pdf](../01_Zadaci_za_ucenike/zadaci_za_ucenike.pdf), [sifrat.txt](../02_Programski_primeri/sifrat.txt), [cezar.py](../02_Programski_primeri/cezar.py) i [pocetak_drugi_cas.py](../02_Programski_primeri/pocetak_drugi_cas.py). Modul [cezar.py](../02_Programski_primeri/cezar.py) obezbeđuje poznatu funkciju za dešifrovanje. U početnom programu učenici pišu petlju za proveru ključeva, funkciju za brojanje i prikaz rezultata. Početna tabela za analizu već je u listiću. Prebrojavanjem se učestalosti iz šifrata upoređuju sa tabelom. Predložene zamene proveriti pri zajedničkom poređenju sa izvornim tekstom.

[frekvencijska_analiza.py](../02_Programski_primeri/frekvencijska_analiza.py) je potpuno rešenje. Pokrenuti `python frekvencijska_analiza.py`. Za kratki šifrat ključ 3 daje `PORUKA JE SAKRIVENA`. Duži šifrat ima 535 slova, a najčešći znaci su Q 76, O 62, G 44, T 36, P 31 i L 30.

[dodatni_zadatak.py](../02_Programski_primeri/dodatni_zadatak.py) poredi relativne učestalosti celog šifrata i prvih 100 slova. Pokrenuti `python dodatni_zadatak.py`. [izvorni_tekst.txt](../02_Programski_primeri/izvorni_tekst.txt) sadrži tekst pre zamene slova, a [referentni_uzorak.txt](../02_Programski_primeri/referentni_uzorak.txt) nezavisan uporedni tekst od 730 slova. Njegova raspodela nije statistička norma srpskog jezika.

Tekstualnu datoteku programi učitavaju iz svog direktorijuma, nezavisno od mesta pokretanja. Na Windowsu otvoriti odgovarajući BAT fajl. Osnovno rešenje može se pokrenuti i datotekom POKRENI_FREKVENCIJSKA_ANALIZA.bat iz foldera nastavne jedinice. Prozor drugog časa ostaje otvoren posle završetka i zatvara se dugmetom X. Razmaci, interpunkcija i novi redovi ne računaju se kao slova. Zamena i način zapisivanja objašnjeni su u nastavničkom PDF-u.
