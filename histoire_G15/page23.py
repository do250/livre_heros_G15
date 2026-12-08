from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page23(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Un peu plus loin, vous apercevez un Hermite. \nIl semble être calme et vous fait signe de vous approcher.")
    print("1 - Aller lui parler   2 - L'ignorer et continuer votre chemin")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 24
    elif choix == "2":
        passer_suite()
        res = 26 
    else:
        print("Choix invalide.")
        passer_suite()
        res = 23                 # on reste sur cette page

    return res 
