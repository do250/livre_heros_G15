from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page25(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("En partageant votre histoire avec l'Hermite, il vous regarde avec un air grave. \nIl vous dit qu'il comprend votre inquiétude pour votre soeur, mais qu'il ne peut pas vous aider davantage. \nCependant, il vous remercie d'avoir partagé cette information avec lui et vous offre un picto d'attaque.")
    print("1 - Prendre le picto nommé '...'   2 - Prendre le picto nommé '...'")
    choix: str = input("> ")

    if choix == "1":
        #rajouter attaque dans le dict (peut être mettre le dict d'aattque dans le gameState)
        passer_suite()
        res = 26
    elif choix == "2":
        #rajouter attaque dans le dict (peut être mettre le dict d'aattque dans le gameState)
        passer_suite()
        res = 26
    else:
        print("Choix invalide.")
        passer_suite()
        res = 25                 # on reste sur cette page

    return res 
