from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page24(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("L'Hermite vous raconte la légende des rêveurs d'Illumis. \nIl vous raconte que certaines personnes sont capables de voir l'avenir dans leurs rêves.")
    print("1 - Lui parler de votre soeur   2 - Ne rien lui dire, il pourrait être dangereux")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 25
    elif choix == "2":
        passer_suite()
        res = 26 
    else:
        print("Choix invalide.")
        passer_suite()
        res = 24                 # on reste sur cette page

    return res 
