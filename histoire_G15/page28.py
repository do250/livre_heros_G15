from OUTILS.volley_gestral import volley_gestral
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page28(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Juste en dessous de la statue vous remarquez des dessins gravés dans la pierre. A côté vous remarquez un petit bonhomme, il a l'air innofensif. Vous le reconnaissez ! C'est un Gestral. On vous avait raconté dans le passé un conte sur les Gestrals, des créatures qui adorent jouer.")
    print("Le Gestral vous propose de jouer au volley.")

    victoire: bool = volley_gestral(gameState)
    if victoire == True:
        print("Vous avez gagné le jeu de volley. Le Gestral se met à vous ignorer...")
    else:
        print("Vous avez perdu le jeu de volley. Le Gestral commence à se moquer de vous il vous propose de vous laisser tranquille si vous refaites une partie contre lui et que vous gagnez ou si vous lui donner un picto de vitesse.")
        print("1 - Refaire une partie contre le Gestral   2 - Lui donner un picto de vitesse")
        choix: str = input("> ")
        if choix == "1":
            victoire: bool = volley_gestral(gameState)
            if victoire == True:
                print("Vous avez gagné le jeu de volley. Le Gestral se met à vous ignorer...")
            else:
                print("Vous avez perdu le jeu de volley. Le Gestral continue à se moquer de vous... Vous commencez à perdre patience.")
                print("1 - Lui mettre un coup de pied   2 - Lui donner un picto de vitesse")
                choix: str = input("> ")
                if choix == "1":
                    print("Vous mettez un coup de pied au Gestral. Il se met à vous attaquer. Vous êtes obligé de fuir et de retourner à la plage.")
                    passer_suite()
                    res = 13
                elif choix == "2":
                    print("Vous donnez un picto de vitesse au Gestral. Il se met à vous ignorer...")
                    print("Votre vitesse passe de" , gameState["vitesse"], " à " , gameState["vitesse"] - 5)
                    gameState["vitesse"] = gameState["vitesse"] - 5
        elif choix == "2":
            print("Vous donnez un picto de vitesse au Gestral. Il se met à vous ignorer...")
            print("Votre vitesse passe de" , gameState["vitesse"], " à " , gameState["vitesse"] - 5)
            gameState["vitesse"] = gameState["vitesse"] - 5

    print("Après cela, vous remarquez que les dessins sur la statue représentent un picto-mère qui pointe vers 4 chemins différents. Vous comprenez qu'un quatrième chemin existe, mais qu'il faut prendre les 3 fragments du picto-mère et retourner à la plage pour y accéder.")
    print("1 - Prendre le fragment du picto-mère et retourner à la plage")
    choix: str = input("> ")

    if choix == "1":
        gameState["checkpoint_foret"] = True 
        gameState["fragment_picto_mere"] = gameState["fragment_picto_mere"] + 1
        passer_suite()
        res = 13
    else:
        print("Choix invalide.")
        passer_suite()
        res = 28                 # on reste sur cette page

    return res 
