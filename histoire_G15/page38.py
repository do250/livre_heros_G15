from OUTILS.parade import parade
from OUTILS.combat import combat_broyeur_toiles
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page38(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Derrière la porte, une créature faite de milliers de toiles est présente. \nC'est un broyeur de toile !")
    print("D'un coup il lève tous ses bras et charge un coup titanesque. \nL'attaque est lente, mais vous pouvez tenter de la parer !\n")

    reussite: bool = parade(gameState)
    if reussite == True:
        print("Vous parez le grand coup et profitez de l'ouverture pour contre-attaquer. \nLe Broyeur de Toiles est déstabilisé, son armure de toiles est fissurée !")
        gameState["bonus_degats"] = gameState["bonus_degats"] + 3
        print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
    else:
        print("Le grand coup vous coupe le soufle. Vous commencez le combat blessé.")
        gameState["vie"] = gameState["vie"] - 5
        print("Vous perdez 5 points de vie. Il vous reste", gameState["vie"], "points de vie.")

    if gameState["vie"] <= 0:
        passer_suite()
        res = -1
    else:
        resultat_combat: bool = combat_broyeur_toiles(gameState)
        if resultat_combat == True:
            print("\nLe Broyeur de Toiles explose en toile déchirée. \nAu centre de la salle, sur un socle de pierre, un fragment du picto-mère vous attend.")
            
            passer_suite()
            res = 39
        elif resultat_combat == False:
            passer_suite()
            res = -1

    return res