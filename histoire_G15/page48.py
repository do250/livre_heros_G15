from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page48(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("En avancant dans le coeur de l'Atelier vous voyez la toile-mère entièrement.\bElle est immense et encore vivante. \nC'est d'elle que vient la peinture du continent. \nC'est d'elle que vient la Gomme. \nVos trois fragments du picto-mère brillen comme s'ils voulaient rentrer chez eux.\n")

    print("1 - Détruire la toile-mère : sans elle, plus de peinture, plus de Gomme")
    print("2 - Finir le chef-d'oeuvre de la Peintresse : quelqu'un doit bien peindre ce monde")
    if gameState["culpabilité"] == False and gameState["sophie_gommee"] == False: #sophie vivante, alors fin : le nouveau tableau
        print("3 - Recoudre la toile-mère avec vos trois fragments et l'aide de Sophie")

    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 49 #fin : la toile déchirée
    elif choix == "2":
        passer_suite()
        res = 51 #fin : le chef-d'oeuvre
    elif choix == "3" and gameState["culpabilité"] == False and gameState["sophie_gommee"] == False:
        passer_suite()
        res = 52 #fin : le nouveau tableau
    else:
        print("Choix invalide.")
        passer_suite()
        res = 48                 # on reste sur cette page

    return res
