from OUTILS.combat import combat_nevron_classique

def page20(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Vous décidez d'ignorer l'enfant et de poursuivre votre chemin. Vous arrivez juste avant le sommet de la falaise. Vous apercevez un fragment du picto-mère tout en haut. Mais un Névron se dresse devant vous !")

    resultat_combat: bool = combat_nevron_classique(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        res = 17
    elif resultat_combat == False:
        res = -1
    
    return res
