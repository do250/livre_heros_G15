from OUTILS.confort_de_jeu import effacer

def page1(gameState: dict) -> int:
    effacer()
    
    res: int = -2                     # par défaut : cas non prévu

    print("Vous vous réveillez à Illumis, la cloche retentit. La gomme est passée cette nuit. \nChaque année, la peintresse passe et efface un centième de la population. Cela dure depuis pas moins de 67 ans. \nCette nuit, votre voisin a disparu.\n")
    print("Votre soeur arrive devant vous, persuadée que tout va sombrer.")
    print("1 - Consoler votre soeur (Sophie)   2 - Aller voir directement l'expédition qui se prépare au port")
    choix: str = input("> ")

    if choix == "1":
        input("\033[0;37m(Appuyer sur Entrée pour continuer)\033[0m")#explication cf OUTILS/confort_de_jeu.py
        res = 2
    elif choix == "2":
        print("Un sentiment de culpabilité vous envahi.")
        gameState["culpabilité"] = True
        input("\033[0;37m(Appuyer sur Entrée pour continuer)\033[0m")#explication cf OUTILS/confort_de_jeu.py
        res = 5
    else:
        print("Choix invalide.")
        input("\033[0;37m(Appuyer sur Entrée pour continuer)\033[0m")#explication cf OUTILS/confort_de_jeu.py
        res = 1                  # on reste sur cette page

    return res
