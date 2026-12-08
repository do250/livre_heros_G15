from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page14(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("En arrivant devant la falaise, vous vous retrouvez devant 2 chemins. \nL'un paraît risqué mais court, l'autre est trop long pour voir ce qu'il cache.")
    print("1 - Prendre le chemin court   2 - Prendre le chemin long")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 15
    elif choix == "2":
        passer_suite()
        res = 18
    else:
        print("Choix invalide.")
        passer_suite()
        res = 14                  # on reste sur cette page

    return res
