from hashlib import sha256

poruka = "SASTANAK U 8"
h = sha256(poruka.encode("utf-8")).hexdigest()
print(h)
print(len(h))

if __name__ == "__main__":
    import os
    if os.environ.get("KRIPTO_POKRETAC") != "1":
        try:
            input("\nPritisni Enter za zatvaranje...")
        except EOFError:
            pass
