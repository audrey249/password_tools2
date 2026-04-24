<<<<<<< HEAD
import sys
from utils import validate_ip, parse_ports
from scanner import scan_ports

def main():
    try:
        ip = input("Entrez l'adresse IP cible : ")
        if not validate_ip(ip):
            print("Adresse IP invalide.")
            sys.exit(1)

        num_port = input("Entrez la plage de ports:")
        try:
            ports = parse_ports(num_port)
        except ValueError as e:
            print(e)
            sys.exit(1)

        print(f"\nScan en cours sur {ip}...\n")
        ouvert_ports = scan_ports(ip, ports)

        if ouvert_ports:
            print("Ports ouverts détectés :")
            for port in ouvert_ports:
                print(f" - Port {port}")
        else:
            print("Aucun port ouvert détecté.")

    except Exception as e:
        print(f"Erreur : {e}")

if __name__ == "__main__":
    main()
=======
from generator import gen_mdp
from checker import verif_mdp
from utils import saisir_longr
def menu():
    while True:
        print("\n ===== MENU DE SECURITE DE NOTRE SYSTEME =====")
        print("1. Générer un mot de pass")
        print("2.Tester un mot de pass")
        print("3. Qitter")
        choix = input("votre choix:")
        if choix == "1":
            print(f"Mot de pass généré est {gen_mdp(12)}")
            #longr_valider = saisir_longr()
            #print(f" La longeur choisie est: {longr_valider}")
        elif choix =="2":
            mdp_test = input(" Entrez un mot de pass et voir")
            niveau, conseil = verif_mdp(mdp_test)
            print(f"Niveau: {niveau}")
            print(f"Conseils: {conseil}")
        elif choix == "3":
            print("Fermeture")
            break
        else:
            print("Choix non pris en compte!")
if __name__ == "__main__":
    menu()
>>>>>>> 1cb5eb43bf471a7e52c2dbd2cf9305d720cee120
