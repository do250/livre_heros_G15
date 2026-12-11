from OUTILS.confort_de_jeu import effacer

def page51(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous ramassez le long pinceau. Il est chaud, et il sait déjà ce que vous voulez peindre. \nLa toile-mère attend 67 ans que quelqu'un devait la finir...\n")

    if gameState["culpabilité"] == False:
        print("Sophie vous appelle depuis la porte. Vous ne vous retournez pas. \nDans la toile-mère, il y a tout le temps du monde, et toutes les couleurs.\n")
    else:
        print("Dehors, la Gomme continuera de passer chaque année. \nDans la toile-mère, il y a tout le temps du monde, et toutes les couleurs.\n")

    print("Vous posez le premier coup de pinceau. Puis un deuxième. Puis vous oubliez Illumis...")
    print("\n=== FIN — Le Chef-d'oeuvre ===")
    res = 0

    return res