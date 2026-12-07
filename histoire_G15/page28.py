def page28(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Juste en dessous de la statue vous remarquez des dessins gravés dans la pierre. (suite pas encore écrite)")

    #rajouter jeu volley_gestral (changer texte pour introduire gestral), si victoire alors picto-mère, si défaite alors on négocie avec le gestral
    
    print("Après cela, vous remarquez que les dessins représentent un picto-mère qui pointe vers 4 chemins différents. Vous comprenez qu'un quatrième chemin existe, mais qu'il faut prendre les 3 fragments du picto-mère et retourner à la plage pour y accéder.")
    print("1 - Prendre le fragment du picto-mère et retourner à la plage")
    choix: str = input("> ")

    if choix == "1":
        gameState["checkpoint_foret"] = True 
        gameState["fragment_picto_mere"] = gameState["fragment_picto_mere"] + 1
        res = 13
    else:
        print("Choix invalide.")
        res = 28                 # on reste sur cette page

    return res 
