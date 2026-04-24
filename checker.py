def verif_mdp(mdp):
    score = 0
    retour = []
    if len(mdp) > 12:
        score += 1
    else:
        retour.append("Augmentez votre mot de pass")
    if any(c.isupper() for c in mdp) and any(c.isdigit() for c in mdp):
        score += 1
    else:
        retour.append("Ajouter des 'MAJUSCULES' et des 'minuscules'")
    motifs_faibles = [ '1234', '0000', 'password', '1234567890','', 'admin']
    if any(motif in mdp.lower() for motif in motifs_faibles):
        retour.append("Mot de pass très 'Evident'")
        return retour
    if score == 2:
        print("mot de pass très 'Fort'")
    elif score ==1:
        print("mot de pass 'Moyen'")
        return retour
    else:
        print("mot de très 'Faible'")
        return retour
    