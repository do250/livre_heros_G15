from OUTILS.confort_de_jeu import effacer

def page52(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous posez les trois fragments du picto-mère sur la toile-mère. \nA l'endroit de la déchirure, une couture se referme. Sophie pose ses mains sur les votres, ses rêves et la toile-mère racontent enfin la même histoire.\n")
    print("La Peintresse, sans force, vous regarde recoudre son monde. \n« Tant d'année à chercher quelqu'un à qui laisser mes pinceaux... »\n")
    print("La Gomme s'arrête de passer. \nPas parce que quelqu'un a détruit quelque chose, mais parce que quelqu'un a promis de continuer à peindre.\n")

    print("\n=== FIN — Le Nouveau Tableau ===")
    res = 0

    return res