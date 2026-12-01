"""Citanje podataka: ovaj program NE sprovodi validaciju sertifikata."""

if __name__ == "__main__":
    from pokretanje_sestog_casa import pokreni
    pokreni(__file__)

from pathlib import Path
from cryptography import x509

osnova = Path(__file__).resolve().parent
s = x509.load_pem_x509_certificate((osnova / "ana_sertifikat.pem").read_bytes())
print("Subjekt:", s.subject.rfc4514_string())
print("Izdavalac:", s.issuer.rfc4514_string())
print("Vazi od:", s.not_valid_before_utc.isoformat())
print("Vazi do:", s.not_valid_after_utc.isoformat())
print("Serijski broj:", s.serial_number)
k = s.public_key()
print("Javni kljuc: RSA", k.key_size, "bita")
print("Javni eksponent:", k.public_numbers().e)
print("Modul:", k.public_numbers().n)

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
