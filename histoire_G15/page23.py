def page23(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Un peu plus loin, vous apercevez un Hermite. Il semble être calme et vous fait signe de vous approcher.")
    print("1 - Aller lui parler   2 - L'ignorer et continuer votre chemin")
    choix: str = input("> ")

    if choix == "1":
        res = 24
    elif choix == "2":
        res = 26 
    else:
        print("Choix invalide.")
        res = 23                 # on reste sur cette page

    return res 
