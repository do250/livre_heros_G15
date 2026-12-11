from OUTILS.confort_de_jeu import effacer

def page49(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous plantez les fragments du picto-mère au centre de la toile-mère. \nLe tableau se déchire de l'intérieur, couleur après couleur. \nLa Gomme n'a plus de main qui la tienne.\n")

    if gameState["culpabilité"] == False:
        print("Sophie prend votre main, son carnet ouvert sur une dernière page blanche. \nIl ne reste plus qu'a peindre ce que vous voulez voir.\n")
    elif gameState["sophie_gommee"] == True:
        print("Sophie n'est plus là. Vous reposez son carnet au centre de l'atelier, ouvert sur sa dernière page à moitié peinte. \nIllumis est sauvée mais vous ne saurez jamais si ça valait ce prix.\n")
    else:
        print("Vous repartez vers la plage seul. \nA Illumis Sophie vous attend. Il faudra lui raconter ce que vous avez effacé ici.\n")

    print("\n=== FIN — La Toile Déchirée ===")
    res = 0

    return res