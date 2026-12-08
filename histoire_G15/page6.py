from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page6(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Le recruteur veut jauger votre niveau. \nCependant l'embarcation approche, le temps presse. Il vous propose un pile ou face. \nSi vous devinez le bon côté de la pièce, vous recevrez une récompense. En revanche, si vous vous trompez vous devrez lui donner quelque chose.")
    print("1 - Accepter de jouer   2 - Refuser de jouer")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 7
    elif choix == "2":
        passer_suite()
        res = 10
    else:
        print("Choix invalide.")
        passer_suite()
        res = 6                  # on reste sur cette page

    return res
