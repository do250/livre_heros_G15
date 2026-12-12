from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page9(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous avez perdu, vous décidez d'offrir un picto de vitesse.")
    print("1 - Offrir un picto de vitesse")
    choix: str = input("> ")

    if choix == "1":
        gameState["vitesse"] = gameState["vitesse"] - 3
        print("Votre vitesse diminue de 5. Elle est maintenant de:", gameState["vitesse"])
        passer_suite()
        res = 10
    else:
        print("Choix invalide.")
        passer_suite()
        res = 9                  # on reste sur cette page

    return res
