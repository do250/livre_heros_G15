from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page8(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Comme promis le recruteur vous offre une récompense. \nVous avez le choix entre un picto de vie et un picto de vitesse.")
    print("1 - Prendre le picto de vie   2 - Prendre le picto de vitesse")
    choix: str = input("> ")

    if choix == "1":
        gameState["vie"] = gameState["vie"] + 5
        print("Votre vie augmente de 5. Elle est maintenant de:", gameState["vie"])
        passer_suite()
        res = 10
    elif choix == "2":
        gameState["vitesse"] = gameState["vitesse"] + 5
        print("Votre vitesse augmente de 5. Elle est maintenant de:", gameState["vitesse"])
        passer_suite()
        res = 10
    else:
        print("Choix invalide.")
        passer_suite()
        res = 8                  # on reste sur cette page

    return res
