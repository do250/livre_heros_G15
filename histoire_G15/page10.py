from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page10(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    if gameState["culpabilité"] == True:
        print("Vous embarquez avec l'équipage vers le continent inconnu. \nLe sentiment de culpabilité de par l'abandon de votre jeune soeur se fait toujours ressentir.")
    elif gameState["culpabilité"] == False:
        print("Vous embarquez avec votre soeur et l'équipage vers le continent inconnu. \nVotre soeur est contente d'être avec vous.")

    print("1 - Continuer vers le continent inconnu")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 11
    else:
        print("Choix invalide.")
        passer_suite()
        res = 10                  # on reste sur cette page

    return res
