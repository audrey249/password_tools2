import string
import random
def gen_mdp(long):
    try:
        carac = string.ascii_letters + string.digits + string.punctuation
        mdp = ""
        if long < 12:
            print("Non, mot de pass trop cours!")
        elif long > 25:
            print("Non, mot de pass trop long!")
        else:
            for c in range(long):
                mdp += random.choice(carac)
            print(f"votre mot de pass généré est:{mdp}")
    except Exception as e:
        print(f"Une erreur est survenu {e}")
gen_mdp(18)