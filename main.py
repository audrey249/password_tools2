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