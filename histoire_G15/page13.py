from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page13(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Trois chemins s'offrent à vous. Se diriger vers :")

    if gameState["checkpoint_falaise"] == False: # on vérifie que le joueur n'a pas déjà était dans une des zones, si le joueur a déjà fait une zone alors le chemin ne s'affiche pas
        print("1 - La Falaise des Pictos")
    if gameState["checkpoint_foret"] == False:
        print("2 - La Forêt Blanche")
    if gameState["checkpoint_ruine"] == False:
        print("3 - Les Ruines de l'Atelier")
    if gameState["fragment_picto_mere"] == 3: #si le joueur a récupéré les 3 fragments du picto-mère, alors on lui propose le 4ème chemin
        print("4 - L'Atelier de la Peintresse")


    choix: str = input("> ")

    if choix == "1" and gameState["checkpoint_falaise"] == False: # on met deux conditions car si le joueur a déjà fait la zone 1 mais sélectionne "1" sur le clavier, alors on lui retourne "Choix invalide."
        passer_suite()
        res = 14 #1ere page falaise
    elif choix == "2" and gameState["checkpoint_foret"] == False:
        passer_suite()
        res = 21 #1ere page foret blanche
    elif choix == "3" and gameState["checkpoint_ruine"] == False:
        passer_suite()
        res = 13 #1ere page ruines ateliers
        print("page pas encore faite")
    elif choix == "4" and gameState["fragment_picto_mere"] == 3:
        passer_suite()
        res = 13 #1ere page atelier de la peintresse
    else:
        print("Choix invalide.")
        passer_suite()
        res = 13                  # on reste sur cette page

    return res