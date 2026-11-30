def page18(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Vous décidez de poursuivre par le chemin long. En plein milieu du chemin vous trouvez un petit enfant qui semble être perdu.")
    print("1 - Aller lui parler   2 - L'ignorer")
    choix: str = input("> ")

    if choix == "1":
        res = 19
    elif choix == "2":
        res = 20 
    else:
        print("Choix invalide.")
        res = 18                  # on reste sur cette page

    return res 
