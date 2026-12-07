def page32(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Vous entrez dans une grande salle dont le mur du fond est entièrement peint. Vous remarquez une toile déchirée. La déchirure brille au milieu, en vous approchant vous voyez une sorte de trou qui semble aspirer tout ce qui se trouve autour.")
    print("De l'autre côté de la pièce remplie vous voyez un chemin vers le coeur des ruines. Mais vous entendez aussi quelque chose respirer dans l'obscurité du couloir.")
    print("1 - Passer dans la déchirure de la toile   2 - Prendre le couloir de droite")
    choix: str = input("> ")

    if choix == "1":
        print("Vous traversez la toile. Le monde peint vous aspire, puis vous recrache au milieu de l'atelier de l'apprenti.")
        print("Accroché au mur, un picto rare brille : le picto de la Toile Vivante. Vos attaques gagnent en puissance !")
        gameState["bonus_degats"] = gameState["bonus_degats"] + 3
        print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
        res = 34
    elif choix == "2":
        print("En reculant de la toile déchirée une silhouette géante se dresse devant vous ! Un Névron vous attendait !")
        res = 33
    else:
        print("Choix invalide.")
        res = 32                  # on reste sur cette page

    return res