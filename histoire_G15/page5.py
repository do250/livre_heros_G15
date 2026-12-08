from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page5(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous arrivez au port d'Illumis. Un recruteur vous demande si vous voulez vous engagez dans l'expédition. \nVous hésitez mais vous savez que c'est le seul moyen de sauver Illumis.")
    print("1 - Partir directement pour l'expédition   2 - Parler quelques minutes de plus avec le recruteur")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 10
    elif choix == "2":
        passer_suite()
        res = 6
    else:
        print("Choix invalide.")
        passer_suite()
        res = 5                  # on reste sur cette page

    return res
