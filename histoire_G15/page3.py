from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page3(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("En regardant le carnet, vous découvez des paysages du continent inconnus. \nSophie vous raconte qu'elle voit ces paysages dans ses rêves.\n")
    print("Vous expliquez à Sophie, que vous allez partir à l'expédition. \nSophie à très envie de venir avec vous, mais l'expédition est trop dangereuse et Sophie risque d'y laisser sa vie.")
    print("1 - Lui demander de venir avec vous   2 - La laisser et partir sans elle")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 4
    elif choix == "2":
        print("Un sentiment de culpabilité vous envahi.")
        gameState["culpabilité"] = True
        passer_suite()
        res = 5
    else:
        print("Choix invalide.")
        passer_suite()
        res = 3                  # on reste sur cette page

    return res
