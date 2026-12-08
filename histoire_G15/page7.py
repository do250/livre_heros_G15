import random
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page7(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous avez accepter de jouer.")

    pile_ou_face: str = random.choice(["pile", "face"])[0] # choisi une valeur aléatoire entre "pile" et "face". Le [0] permet de retourner une chaine de caractère, sans le [0] random.choice renvoie la liste contenant le résultat du tirage

    print("1 - Pile   2 - Face")
    choix: str = input("> ")

    if choix == "1":
        if pile_ou_face == "pile":
            print("Vous avez gagné.")
            passer_suite()
            res = 8
        else:
            print("Vous avez perdu.")
            passer_suite()
            res = 9
    elif choix == "2":
        if pile_ou_face == "face":
            print("Vous avez gagné.")
            passer_suite()
            res = 8
        else:
            print("Vous avez perdu.")
            passer_suite()
            res = 9
    else:
        print("Choix invalide.")
        passer_suite()
        res = 7    

    return res
