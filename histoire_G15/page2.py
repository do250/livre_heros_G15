from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page2(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous essayez de consoler votre soeur.\n")
    print("Vous découvrez que Sophie dessine dans un carnet des endroits d'Illumis inconnus de tous. \nVous vous questionnez sur ces images : d'où viennent-elles ?")
    print("1 - Regarder le carnet de Sophie   2 - Laisser Sophie tranquille : elle a envie d'être seule... ")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 3
    elif choix == "2":
        print("Un sentiment de culpabilité vous envahi.")
        gameState["culpabilité"] = True
        passer_suite()
        res = 5
    else:
        print("Choix invalide.")
        passer_suite()
        res = 2                  # on reste sur cette page

    return res
