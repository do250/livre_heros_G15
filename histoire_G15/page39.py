from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page39(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous saisissez le fragment du picto-mère. \nDerrière lui, une fresque inachevée recouvre tout le mur. \nElle montre la Peintresse, quand elle était jeune, tenant par la main une petite fille.\n Les yeux de la petite fille ressemble étrangement aux yeux de Sophie.\n")
    print("La toile suivante a été arrachée. \nDans cette déchirure vous voyez une porte entrouverte. \nCette porte mène vers le vrai atelier, celui où la Peintresse peint encore.\n")
    
    if gameState["culpabilité"] == False:
        print("Sophie pose sa main sur la fresque. \nElle vous dit qu'elle comprend enfin ses rêves...\n")

    gameState["checkpoint_ruine"] = True

    gameState["fragment_picto_mere"] = gameState["fragment_picto_mere"] + 1

    print("Avant de repartir, la toile arrachée bouge devant vous...")
    print("1 - Arracher un bout de tissu de la toile ")# guidera dans le vrai atelier mais la Peintresse remarque le vol et se prépare
    print("2 - Détruire la toile arrachée")#la Peintresse est aveuglée et ne peut rien préparer contre vous mais le geste la met en rage
    print("3 - Ne rien toucher et repartir en silence")# personne ne sait que vous êtes venus mais il faudra trouver votre chemin seul dans le vrai atelier
    choix: str = input("> ")

    if choix == "1":
        print("Vous arrache un bout de tissu de la toile. Il reste chaud dans votre main, comme s'il vivait encore.")
        print("Quelque part, très loin, un pinceau s'arrête de peindre. \nElle sait que vous venez...")
        gameState["tissu_arrache"] = True
        print("Vous retournez à la plage.")
        passer_suite()
        res = 13
    elif choix == "2":
        print("Vous déchirez la toile arrachée jusqu'au dernier bout. Un cri résonne dans toute la pièce.")
        print("Elle l'a senti et elle est furieuse mais ses yeux et ses oreilles viennent de s'effacer. \nElle ne sait plus rien de vous...")
        gameState["toile_detruite"] = True
        print("Vous retournez à la plage.")
        passer_suite()
        res = 13
    elif choix == "3":
        print("Vous ne touchez à rien. \nEn vous éloignant, vous auriez juré que l'oeil peint au fond de la salle vous a suivi du regard puis a arreté avec un air indiférent...")
        print("Vous retournez à la plage.")
        passer_suite()
        res = 13
    else:
        print("Choix invalide.")
        passer_suite()
        res = 39                  # on reste sur cette page

    return res