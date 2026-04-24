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