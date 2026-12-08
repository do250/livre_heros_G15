from OUTILS.combat import combat_nevron_classique
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page16(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous utilisez la corde.")

    if gameState["vent_fort"] == True:
        print("Le vent soufle trop fort, la corde casse !")
        passer_suite()
        res = -1
    else:
        print("Vous poursuivez, en toute sécurité. Vous vous retrouvez face à un Névron (monstre) !")

        resultat_combat: bool = combat_nevron_classique(gameState)
        if resultat_combat == True:
            print("Vous avez gagné !")
            passer_suite()
            res = 17
        elif resultat_combat == False:
            passer_suite()
            res = -1

    
    return res