def sifruj(poruka, pomeraj):
    rezultat = ""
    for znak in poruka:
        if znak == " ":
            rezultat += znak
        else:
            x = ord(znak) - ord("A")
            y = (x + pomeraj) % 26
            rezultat += chr(ord("A") + y)
    return rezultat


def desifruj(poruka, pomeraj):
    return sifruj(poruka, -pomeraj)



def hes(tekst):
    from hashlib import sha256
    return sha256(tekst.encode("utf-8")).hexdigest()
