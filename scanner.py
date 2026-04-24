import socket
import time

def scan_ports(ip: str, ports: range, delay: float = 0.5):
    open_ports = []
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        try:
            result = s.connect_ex((ip, port))
            if result == 0:
                open_ports.append(port)
        except KeyboardInterrupt:
            print("\nInterruption utilisateur.")
            break
        except socket.error:
            print(f"Erreur réseau sur le port {port}")
        finally:
            s.close()
        time.sleep(delay)
    return open_ports
