from OUTILS.volley_gestral import volley_gestral
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page45(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Le combat est inévitable, il faut se préparer avant d'entrer dans le coeur de l'Atelier. \nAutour de la toile-mère, l'atelier est rempli d'outils de peintre. \nMais un Gestral s'est installé ici, assis sur un tas de toiles. \nIl pointe vos mains vides, puis le mur d'outils. \nIl veut jouer avant de laisser choisir.\n")
    print("1 - Jouer au volley contre le Gestral   2 - L'ignorer et choisir votre outil")
    choix: str = input("> ")

    choix_valide: bool = False #le joueur doit avoir choisi 1 ou 2 pour accéder au mur d'outils

    if choix == "1":
        victoire: bool = volley_gestral(gameState)
        if victoire == True:
            print("\nLe Gestral vous tend un picto de poignet peint par lui même !")
            gameState["bonus_degats"] = gameState["bonus_degats"] + 3
            print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
        else:
            print("\nLe Gestral reprend son picto de poignet en riant. Pas de chance pour vous...")
        choix_valide = True
    elif choix == "2":
        print("\nLe Gestral boude sur son tas de toiles pendant que vous choisissez.")
        choix_valide = True
    else:
        print("Choix invalide.")

    if choix_valide == False:
        passer_suite()
        res = 45                  # on reste sur cette page
    else:
        print("\nSur le mur, un seul outil peut vous aider dans le combat :\n")
        print("1 - Le picto du Poing du Maître")
        print("2 - La Couleur de Vie")
        print("3 - Le Pinceau d'Or")
        choix: str = input("> ")

        if choix == "1":
            print("\nVous prenez le picto du Poing du Maître. \nVous sentez vos muscles devenir plus fort !")
            gameState["bonus_degats"] = gameState["bonus_degats"] + 5
            print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
            passer_suite()
            res = 46
        elif choix == "2":
            print("\nVous buvez la Couleur de Vie. Vous sentez votre corps se régénérer.")
            gameState["vie"] = gameState["vie"] + 15
            if gameState["vie"] > gameState["vie_max"]: #on ne peut pas dépasser la vie max du perso
                gameState["vie"] = gameState["vie_max"]
            print("Votre vie est maintenant de :", gameState["vie"])
            passer_suite()
            res = 46
        elif choix == "3":
            print("\nVous prenez le Pinceau d'Or. Il brille et est prêt à repeindre vos blessures.")
            gameState["inventaire"].append({"nom": "pinceau d'or", "soin": 15})
            passer_suite()
            res = 46
        else:
            print("Choix invalide.")
            passer_suite()
            res = 45                  # on reste sur cette page

    return res