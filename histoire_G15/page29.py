def page29(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("La forêt s'assombrit. Vous vous enfoncez tellement que vous ne voyez plus le ciel. Vous ressentez un sentiment d'oppression.")
    print("Le sentiment d'oppression vous fait perdre de la vitesse. Vous vous sentez plus lent. Votre vitesse passe de", gameState["vitesse"], "à", gameState["vitesse"] - 5)
    gameState["vitesse"] = gameState["vitesse"] - 5

    if gameState["culpabilité"] == False:
        print("Votre soeur tombe se prend les pieds dans une racine et tombe. En essayant de l'aider, vous vous blessez, vous commencez à saigner.")
        gameState["saignement"] = True

    print("1 - Partir le plus vite possible de cet endroit sombre")
    choix: str = input("> ")

    if choix == "1":
        res = 26
    else:
        print("Choix invalide.")
        res = 29                 # on reste sur cette page

    return res 
