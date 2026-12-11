from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page37(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Au sommet des ruines, une porte de pierre barrée de trois sceaux vous bloque le passage. \nAu-dessus, une énigme gravée, vous voyez : « L'ÉNIGME DU TRIPLE PINCEAU ».\n")
    print("« Chaque toile porte un coup de pinceau de plus que la précédente, et la première toile n'en porte qu'un. \nQuand le peintre a posé son 21e coup de pinceau, il s'est arrêté : la dernière toile était pleine. \nCombien de toiles a-t-il peintes ? »\n")

    print("Vous vous souvenez de certains indices : 1 - les prêtres comptaient tout, même les coups de pinceau   2 - la lettre de l'Expédition 0 : « elle peint pour se souvenir » et un souvenir ca s'empile.")
    if gameState["indice_atelier"] == True:
        print("Vous vous souvenez aussi de l'indice dans l'atelier : « un coup de plus à chaque fois ». 1 + 2 + 3 + 4 + 5 + 6, cela fait 21.")

    reponse_enigme: str = input("Donner votre réponse\n> ")

    while (reponse_enigme != "6") and (gameState["vie"] > 0): #on exécute la boucle tant que la réponse n'est pas bonne ou que le joueur a encore de la vie
        if reponse_enigme != "6":
            gameState["vie"] = gameState["vie"] - 2
            print("Les trois sceaux clignotent et vous brûlent les doigts. Vous perdez 2 points de vie. Il vous reste", gameState["vie"], "points de vie.")
            if gameState["vie"] > 0:
                reponse_enigme: str = input("Donner votre réponse\n> ")

    if gameState["vie"] <= 0: #on vérifie quee joueur a encore de la vie
        passer_suite()
        res = -1
    else:
        print("\nLes trois sceaux s'ouvrent l'un après l'autre. La porte de pierre fini par s'ouvrir.")
        print("1 - Franchir la porte")
        choix: str = input("> ")
        if choix == "1":
            passer_suite()
            res = 38
        else:
            print("Choix invalide.")
            passer_suite()
            res = 37                  # on reste sur cette page

    return res