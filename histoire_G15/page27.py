from OUTILS.combat import combat_nevron_gardien
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page27(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Le Névron n'a pas aimé votre provocation et se met en position de combat. \nVous vous préparez à l'affronter.")

    resultat_combat: bool = combat_nevron_gardien(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        passer_suite()
        res = 28
    elif resultat_combat == False:
        passer_suite()
        res = -1
    
    return res
