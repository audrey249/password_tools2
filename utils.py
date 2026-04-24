def saisir_longr():
    while True:
        try:
            longr = int(input("Entrez la longueur (8-20) : "))
            if 8 <= longr <= 20:
                return longr
            print("Erreur : doit être entre 8 et 20.")
        except ValueError:
            print("Erreur : Entrez un nombre entier.")