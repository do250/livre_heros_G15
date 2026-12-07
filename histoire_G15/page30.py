def page30(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Vous pénétrez dans les Ruines de l'Atelier. Des toiles déchirées décorent les murs fissurés, la peinture semble encore fraîche malgré 67 ans d'inactivité.")
    print("Une odeur flotte dans l'air. Quelque part au fond, un pinceau gratte la toile.")
    if gameState["culpabilité"] == False:
        print("Sophie vous dit qu'elle a déjà vu cet endroit dans ses rêves. Elle vous previent qu'il ne faut pas rester ici longtemps.")

    print("1 - Entrer par la grande porte effondrée   2 - Suivre le couloir des fresques")
    choix: str = input("> ")

    if choix == "1":
        res = 32
    elif choix == "2":
        res = 31
    else:
        print("Choix invalide.")
        res = 30                  # on reste sur cette page

    return res