from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page12(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous vous approchez du vieil homme. Il vous souhaite la bienvenue. \nVous lui expliquez que vous êtes ici pour arrêter la gomme. L'homme vous explique que pour arrêter cette dernière, il faut récupérer 3 fragments du picto-mère. \nD'après lui il suffit d'aller explorer les différents chemins présent. \nIl vous avertit cependant que les Ruines de l'Atelier sont bien plus dangereuse que le reste. \nLe vieil homme vous souhaite bonne chance !")
    print("1 - Continuer")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 13
    else:
        print("Choix invalide.")
        passer_suite()
        res = 12                  # on reste sur cette page

    return res
