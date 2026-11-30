from OUTILS.combat import combat_nevron_classique

def page19(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("En vous approchant de l'enfant, il se transforme en Névron ! C'était un piège !")


    resultat_combat: bool = combat_nevron_classique(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        res = 20
    elif resultat_combat == False:
        res = -1

    return res