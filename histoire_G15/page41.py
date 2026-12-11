import random
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page41(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Le labyrinthe de toiles s'agite devant vous. \nTrois portes peintes mènent au grand atelier, mais une seule est vraie, et elle change à chaque instant.\n")

    essais: int = 0 #nombre de portes fausses que le joueur a testé
    passee: bool = False

    while passee == False and essais < 3 and gameState["vie"] > 0: #3 essais maximum
        porte_cachee: str = random.choice(["rouge", "verte", "bleue"]) #on tire au hasard la bonne porte
        print("--> Essai", essais + 1, "sur 3 <--")
        print("1 - La porte rouge   2 - La porte verte   3 - La porte bleue")
        choix: str = input("> ")

        if (choix == "1" and porte_cachee == "rouge") or (choix == "2" and porte_cachee == "verte") or (choix == "3" and porte_cachee == "bleue"):
            print("Bonne porte ! Le labyrinthe se referme derrière vous.")
            passee = True
        else:
            print("La porte peinte s'efface et les toiles se resserrent sur vous !")
            gameState["vie"] = gameState["vie"] - 4
            essais = essais + 1
            print("Vous perdez 4 points de vie. Il vous reste", gameState["vie"], "points de vie.")

    if passee == True:
        passer_suite()
        res = 42
    elif gameState["vie"] <= 0:
        passer_suite()
        res = -1
    else:
        print("Après trois essaies raté, les toiles vous laissent passer, mais à quelle prix...")
        gameState["vie"] = gameState["vie"] - 4
        print("Vous réussissez à passer mais vous perdez encore 4 points de vie. Il vous reste", gameState["vie"], "points de vie.")
        if gameState["vie"] <= 0:
            passer_suite()
            res = -1
        else:
            passer_suite()
            res = 42

    return res