<<<<<<< HEAD
import socket

def validate_ip(ip):
    octets = ip.split(".")
    if len(octets) != 4:
        return False
    try:
        for o in octets:
            valeur = int(o)
            if valeur < 0 or valeur > 255:
                return False
        return True
    except ValueError:
        return False
    
def parse_ports(port_range: str):
    try:
        start, end = map(int, port_range.split("-"))
        if 0 <= start <= 65535 and 0 <= end <= 65535 and start <= end:
            return range(start, end + 1)
        else:
            raise ValueError("Plage de ports invalide.")
    except Exception:
        raise ValueError("Format de ports incorrect. Exemple attendu : 20-100")
=======
def saisir_longr():
    while True:
        try:
            longr = int(input("Entrez la longueur (8-20) : "))
            if 8 <= longr <= 20:
                return longr
            print("Erreur : doit être entre 8 et 20.")
        except ValueError:
            print("Erreur : Entrez un nombre entier.")
>>>>>>> 1cb5eb43bf471a7e52c2dbd2cf9305d720cee120
