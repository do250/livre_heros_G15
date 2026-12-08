from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page11(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous arrivez sur une plage, un vieil homme est présent.")
    
    if gameState["culpabilité"] == False:
        print("Sophie vous conseille d'aller lui parler car elle l'a déjà vu dans ses rêves. \nIl pourrait vous donner des informations importantes.")

    print("1 - Aller lui parler  2 - L'ignorer")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 12
    elif choix == "2":
        passer_suite()
        res = 13
    else:
        print("Choix invalide.")
        passer_suite()
        res = 11                  # on reste sur cette page

    return res