def page24(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("L'Hermite vous raconte la légende des rêveurs d'Illumis. Il vous raconte que certaines personnes sont capables de voir l'avenir dans leurs rêves.")
    print("1 - Lui parler de votre soeur   2 - Ne rien lui dire, il pourrait être dangereux")
    choix: str = input("> ")

    if choix == "1":
        res = 25
    elif choix == "2":
        res = 26 
    else:
        print("Choix invalide.")
        res = 24                 # on reste sur cette page

    return res 
