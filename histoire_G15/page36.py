import random
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page36(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("L'escalier débouche sur le pont des couleurs. \nVous arrivez sur une passerelle peinte de cases rouges, vertes et bleues, suspendue au-dessus du vide. \nA chaque instant, une des trois couleurs s'efface et le vide la fait disparaitre.")
    print("Une seule couleur reste stable à chaque traversée. \nIl faut la deviner pour poser le pied dessus.\n")
    print("Une peinture accroché sur le mur vous explique que vous avez le droit à trois tentatives.\n")

    essais: int = 0# nombre de chutes déjà subies
    traversee: bool = False

    while traversee == False and essais < 3 and gameState["vie"] > 0:
        couleur_cachee: str = random.choice(["rouge", "verte", "bleue"]) #couleur tirée aléatoirement
        print("--> Tentative", essais + 1, "sur 3 <--")
        print("1 - Une case rouge   2 - Une case verte   3 - Une case bleue")
        choix: str = input("> ")

        if (choix == "1" and couleur_cachee == "rouge") or (choix == "2" and couleur_cachee == "verte") or (choix == "3" and couleur_cachee == "bleue"):
            print("Bonne couleur ! Les cases", couleur_cachee, "restent stables et vous traversez le pont.")
            traversee = True
        else:
            print("La case s'efface sous votre pied ! Vous vous rattrapez, mais vous vous blessez.")
            gameState["vie"] = gameState["vie"] - 3
            essais = essais + 1
            print("Vous perdez 3 points de vie. Il vous reste", gameState["vie"], "points de vie.")

    if traversee == True:
        res = 37
        passer_suite()
    elif gameState["vie"] <= 0:
        passer_suite()
        res = -1
    else:
        print("Après trois chutes, vous repérez une rampe de secours le long du pont. \nVous décidez de l'emprunter.")
        gameState["vie"] = gameState["vie"] - 3
        print("Vous perdez encore 3 points de vie. Il vous reste", gameState["vie"], "points de vie.")
        if gameState["vie"] <= 0:
            passer_suite()
            res = -1
        else:
            passer_suite()
            res = 37

    return res