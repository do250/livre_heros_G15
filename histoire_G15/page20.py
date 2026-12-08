from OUTILS.combat import combat_nevron_classique
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page20(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous arrivez juste avant le sommet de la falaise. \nVous apercevez un fragment du picto-mère tout en haut. Mais un Névron se dresse devant vous !")

    resultat_combat: bool = combat_nevron_classique(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        passer_suite()
        res = 17
    elif resultat_combat == False:
        passer_suite()
        res = -1
    
    return res
