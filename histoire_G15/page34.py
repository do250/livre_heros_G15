from OUTILS.combat import combat_nevron_gardien
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page34(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous voici dans l'atelier de l'apprenti. L'atelier présente des établis couverts de pinceaux, des pots de peinture séchés depuis des années, et deux pictos encore accrochés au mur.")
    print("Les toiles suspendues au plafond font du bruit, elles ont l'air de surveiller les lieux.")
    print("1 - Prendre le picto du Poing Peint (augmente vos dégâts)   2 - Prendre le picto du Baume Blanc (vous soigne)   3 - Ne rien prendre et observer l'atelier")
    choix: str = input("> ")

    if choix == "1":
        print("Vous décrochez le picto mais les toiles du plafond se détachent et se jettent sur vous et un Névron apparait !")
        gameState["bonus_degats"] = gameState["bonus_degats"] + 3
        print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
        resultat_combat: bool = combat_nevron_gardien(gameState)
        if resultat_combat == True:
            print("Vous repoussez les toiles et continuez votre route.")
            passer_suite()
            res = 35
        elif resultat_combat == False:
            passer_suite()
            res = -1
    elif choix == "2":
        print("Vous décrochez le picto mais les toiles du plafond se détachent et se jettent sur vous et un Névron apparait !")
        gameState["vie"] = gameState["vie"] + 10
        if gameState["vie"] > gameState["vie_max"]: #on ne peut pas dépasser la vie maximale du personnage
            gameState["vie"] = gameState["vie_max"]
        print("Votre vie augmente. Elle est maintenant de :", gameState["vie"])
        resultat_combat: bool = combat_nevron_gardien(gameState)
        if resultat_combat == True:
            print("Vous repoussez les toiles et continuez votre route.")
            passer_suite()
            res = 35
        elif resultat_combat == False:
            passer_suite()
            res = -1
    elif choix == "3":
        print("Vous ne touchez à rien. En observant l'atelier, vous remarquez une écriture griffonnée sur un mur : « le peintre compte ses toiles : un coup de plus à chaque fois, jamais deux pareilles ».")
        gameState["indice_atelier"] = True
        print("Vous notez précieusement cette inscription.")
        passer_suite()
        res = 35
    else:
        print("Choix invalide.")
        passer_suite()
        res = 34                  # on reste sur cette page

    return res