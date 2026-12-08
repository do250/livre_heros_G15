from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page32(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous entrez dans une grande salle dont le mur du fond est entièrement peint. \nVous remarquez une toile déchirée. \nLa déchirure brille au milieu, en vous approchant vous voyez une sorte de trou qui semble aspirer tout ce qui se trouve autour.")
    print("De l'autre côté de la pièce remplie vous voyez un chemin vers le coeur des ruines. \nMais vous entendez aussi quelque chose respirer dans l'obscurité du couloir.")
    print("1 - Passer dans la déchirure de la toile   2 - Prendre le couloir vers le coeur des ruines")
    choix: str = input("> ")

    if choix == "1":
        print("\nVous traversez la toile. Le monde peint vous aspire, puis vous recrache au milieu de l'atelier de l'apprenti.")
        print("Accroché au mur, un picto rare brille : le picto de la Toile Vivante. Vos attaques gagnent en puissance !")
        gameState["bonus_degats"] = gameState["bonus_degats"] + 3
        print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
        passer_suite()
        res = 34
    elif choix == "2":
        print("\nEn reculant de la toile déchirée une silhouette géante se dresse devant vous ! Un Névron vous attendait !")
        passer_suite()
        res = 33
    else:
        print("Choix invalide.")
        passer_suite()
        res = 32                  # on reste sur cette page

    return res