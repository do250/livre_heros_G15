from OUTILS.parade import parade

def page31(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Le couloir des fresques raconte l'histoire du continent en peintures : la fondation d'Illumis, les expéditions, la première Gomme...")
    print("Chaque fresque représente des personnages, mais chaque visage a été gommé, sauf un...")
    print("Sur la dernière fresque, un visage d'enfant est resté intact.")

    if gameState["culpabilité"] == False:
        print("Sophie se reconnait sur cette peinture !")

    print("Soudain une toile accrochée au mur se met à bouger ! Un bras peint en sort et attaque !")

    reussite: bool = parade(gameState)
    if reussite == True:
        print("Vous repoussez le bras peint, la toile retombe...")
        res = 32
    else:
        print("Le bras peint vous frappe avant que vous ne reculiez !")
        gameState["vie"] = gameState["vie"] - 3
        print("Vous perdez 3 points de vie. Il vous reste", gameState["vie"], "points de vie.")
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 32

    return res