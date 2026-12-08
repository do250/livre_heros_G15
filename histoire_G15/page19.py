from OUTILS.combat import combat_nevron_classique
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page19(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("En vous approchant de l'enfant, il se transforme en Névron ! C'était un piège !")


    resultat_combat: bool = combat_nevron_classique(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        passer_suite()
        res = 20
    elif resultat_combat == False:
        passer_suite()
        res = -1

    return res