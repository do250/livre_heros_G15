from OUTILS.combat import combat_nevron_sentinelle
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page22(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("En arrivant dans la clairière, vous apercevez un Névron qui semble vous attendre. \nIl se met en position de combat.")

    resultat_combat: bool = combat_nevron_sentinelle(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        passer_suite()
        res = 23
    elif resultat_combat == False:
        passer_suite()
        res = -1
    
    return res
