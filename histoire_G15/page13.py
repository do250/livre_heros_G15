def page13(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Trois chemins s'offrent à vous. Se diriger vers :")

    if gameState["checkpoint_falaise"] == False: # on vérifie que le joueur n'a pas déjà était dans une des zones, si le joueur a déjà fait une zone alors le chemin ne s'affiche pas
        print("1 - La Falaise des Pictos")
    if gameState["checkpoint_foret"] == False:
        print("2 - La Forêt Blanche")
    if gameState["checkpoint_ruine"] == False:
        print("3 - Les Ruines de l'Atelier")


    choix: str = input("> ")

    if choix == "1" and gameState["checkpoint_falaise"] == False: # on met deux conditions car si le joueur a déjà fait la zone 1 mais sélectionne "1" sur le clavier, alors on lui retourne "Choix invalide."
        res = 14 #1ere page falaise
    elif choix == "2" and gameState["checkpoint_foret"] == False:
        res = 21 #1ere page foret blanche
    elif choix == "3" and gameState["checkpoint_ruine"] == False:
        res = 99 #1ere page ruines ateliers
    else:
        print("Choix invalide.")
        res = 13                  # on reste sur cette page

    return res