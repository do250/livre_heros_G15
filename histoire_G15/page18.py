from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page18(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous décidez de poursuivre par le chemin long. \nEn plein milieu du chemin vous trouvez un petit enfant qui semble être perdu.")
    print("1 - Aller lui parler   2 - L'ignorer")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 19
    elif choix == "2":
        passer_suite()
        res = 20 
    else:
        print("Choix invalide.")
        passer_suite()
        res = 18                  # on reste sur cette page

    return res 
