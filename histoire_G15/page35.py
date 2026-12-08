from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page35(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("La salle suivante est remplie de miroirs de toutes les tailles. \nMais aucun ne renvoie votre reflet. Ils montrent des fragments de souvenirs.")
    print("Dans un miroir, une femme peint un berceau. \nDans un autre, elle tient la main d'un enfant malade. \nDans un troisième, elle peint un visage, et son regard n'est plus humain...")
    print("La femme est la Peintresse, avant qu'elle ne le devienne. \nElle peignait pour quelqu'un qu'elle a perdu.\n")

    if gameState["culpabilité"] == True:
        print("Un dernier miroir s'allume devant vous. \nIl ne montre pas la Peintresse, il vous montre vous tournant le dos à Sophie qui vous suppliait de la laisser venir.")
        print("Vous détourniez déjà les yeux. \nL'image se gomme lentement, comme pour vous punir de l'avoir oubliée.\n")

    print("Au fond de la salle, un escalier peint monte vers le sommet des ruines.")
    print("1 - Emprunter l'escalier peint")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 36
    else:
        print("Choix invalide.")
        passer_suite()
        res = 35                  # on reste sur cette page

    return res