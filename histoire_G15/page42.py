from OUTILS.plus_ou_moins import plus_ou_moins
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page42(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Avant le coeur de l'atelier, vous passez dans une galerie de petites toiles. \nVous reconnaissez les rêves de Sophie : son carnet, la plage, la falaise... \nLa légende de l'Hermite est vraie, la Peintresse peint la nuit dans les rêves des gens.\n")

    if gameState["culpabilité"] == False:
        print("Sophie s'arrête devant une toile où une petite fille danse au milieu d'Illumis.\n")

    print("Un vieux Névron est assis dans un coin, il ne se bat plus. \nIl vous propose un jeu. Retrouver le nombre de coups de pinceau auquel il pense, et vous obtiendrez un picto du rêve éveillé.")
    print("1 - Jouer au jeu du vieux Névron   2 - Refuser et continuer dans la galerie")
    choix: str = input("> ")

    if choix == "1":
        gagne: bool = plus_ou_moins() #le mini-jeu dans OUTILS/plus_ou_moins.py
        if gagne == True:
            print("\nLe vieux Névron vous tend une toile ou le picto du rêve éveillé est présent.\nSophie et vous touchez cette toile pour récupérer le picto. \nMais la galerie entière vient de bouger. Quelque chose sait que vous êtes là...")
            gameState["inventaire"].append({"nom": "picto du rêve éveillé", "vitesse": 10})
            gameState["toile_sophie_touchee"] = True
        else:
            print("\nLe vieux Névron secoue la tête, il est déçu... \nVous continuez sans toucher la toile et surtout sans le picto.")
        passer_suite()
        res = 43
    elif choix == "2":
        print("\nVous longez la galerie sans toucher à rien.")
        passer_suite()
        res = 43
    else:
        print("Choix invalide.")
        passer_suite()
        res = 42                 # on reste sur cette page

    return res