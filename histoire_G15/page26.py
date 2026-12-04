def page26(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Votre chemin se poursuit, vous arrivez devant une statue étrange. Elle semble représenter un ancien héros d'Illumis, mais son visage est effacé par le temps. Derrière la statue vous appercevez un Névron qui semble vous ignorer.")
    
    if gameState["culpabilité"] == False:
        print("Votre soeur vous déconseille très fortement de le provoquer.")

    print("1 - Le provoquer   2 - Le laisser tranquille")
    choix: str = input("> ")

    if choix == "1":
        res = 27
    elif choix == "2":
        res = 28
    else:
        print("Choix invalide.")
        res = 26                 # on reste sur cette page

    return res 
