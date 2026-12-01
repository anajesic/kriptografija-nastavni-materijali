"""Jednokratna priprema iskljucivo nastavnih kljuceva i sertifikata.
Ne pokretati ponovo ako postojece datoteke treba sacuvati.
"""

if __name__ == "__main__":
    try:
        from pokretanje_sestog_casa import pokreni
    except ModuleNotFoundError as greska:
        if greska.name != "pokretanje_sestog_casa":
            raise
    else:
        pokreni(__file__)

from pathlib import Path
from datetime import datetime, timezone
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa

OSNOVA = Path(__file__).resolve().parent
IMENA = ["ana_privatni.pem", "ana_javni.pem", "drugi_privatni.pem",
         "drugi_javni.pem", "izdavac_nastavni.pem", "ana_sertifikat.pem"]
if any((OSNOVA / ime).exists() for ime in IMENA):
    raise SystemExit("Datoteke vec postoje. Priprema nije ponovljena.")

ana = rsa.generate_private_key(public_exponent=65537, key_size=2048)
drugi = rsa.generate_private_key(public_exponent=65537, key_size=2048)
ca = rsa.generate_private_key(public_exponent=65537, key_size=2048)

for ime, kljuc in [("ana", ana), ("drugi", drugi)]:
    (OSNOVA / (ime + "_privatni.pem")).write_bytes(kljuc.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption()))
    (OSNOVA / (ime + "_javni.pem")).write_bytes(kljuc.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo))

pocetak = datetime(2026, 11, 16, tzinfo=timezone.utc)
kraj = datetime(2027, 11, 16, tzinfo=timezone.utc)
izdavac = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,
                                     "Skolski izdavalac - nastavni primer")])
subjekt = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,
                                     "Ana - nastavni primer")])
ca_sert = (x509.CertificateBuilder().subject_name(izdavac)
    .issuer_name(izdavac).public_key(ca.public_key()).serial_number(11000)
    .not_valid_before(pocetak).not_valid_after(kraj)
    .add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True)
    .add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False,
        key_encipherment=False, data_encipherment=False, key_agreement=False,
        key_cert_sign=True, crl_sign=True, encipher_only=None, decipher_only=None),
        critical=True).sign(ca, hashes.SHA256()))
sert = (x509.CertificateBuilder().subject_name(subjekt).issuer_name(izdavac)
    .public_key(ana.public_key()).serial_number(11001)
    .not_valid_before(pocetak).not_valid_after(kraj)
    .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
    .add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False,
        key_encipherment=False, data_encipherment=False, key_agreement=False,
        key_cert_sign=False, crl_sign=False, encipher_only=None, decipher_only=None),
        critical=True).sign(ca, hashes.SHA256()))
for ime, sertifikat in [("izdavac_nastavni.pem", ca_sert),
                        ("ana_sertifikat.pem", sert)]:
    (OSNOVA / ime).write_bytes(sertifikat.public_bytes(serialization.Encoding.PEM))
print("Pripremljeni su nastavni kljucevi i sertifikati.")

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
