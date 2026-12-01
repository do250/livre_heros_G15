def page21(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Vous arrivez dans la Forêt Blanche. La forêt est silencieuse, et vous entendez le vent dans les arbres.")
    print("1 - Avancer vers une clairière (tout à l'air calme)   2 - Avancer dans un coin sombre de la forêt (vous entendez des bruits inquiétants)")
    choix: str = input("> ")

    if choix == "1":
        res = 22
    elif choix == "2":
        res = 29 
    else:
        print("Choix invalide.")
        res = 21                  # on reste sur cette page

    return res 
