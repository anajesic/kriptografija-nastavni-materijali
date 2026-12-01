from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

OSNOVA = Path(__file__).resolve().parent

def ucitaj_privatni(ime):
    return serialization.load_pem_private_key(
        (OSNOVA / ime).read_bytes(), password=None)

def ucitaj_javni(ime):
    return serialization.load_pem_public_key((OSNOVA / ime).read_bytes())

privatni_ana = ucitaj_privatni("ana_privatni.pem")
javni_ana = ucitaj_javni("ana_javni.pem")
javni_drugi = ucitaj_javni("drugi_javni.pem")

def pss():
    return padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                       salt_length=padding.PSS.MAX_LENGTH)

def potpisi(poruka, privatni_kljuc):
    return privatni_kljuc.sign(poruka.encode("utf-8"),
                              pss(), hashes.SHA256())

def proveri(poruka, potpis, javni_kljuc):
    try:
        javni_kljuc.verify(potpis, poruka.encode("utf-8"),
                          pss(), hashes.SHA256())
        return True
    except InvalidSignature:
        return False
