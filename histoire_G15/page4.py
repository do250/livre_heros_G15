from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page4(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Sophie toute souriante, se dirige, avec vous, vers le port.")
    print("1 - Aller au port")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 5
    else:
        print("Choix invalide.")
        passer_suite()
        res = 4                  # on reste sur cette page

    return res
