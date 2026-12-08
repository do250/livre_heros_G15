from ASCII.ascii_enigme import ascii_enigme
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page17(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous arrivez au sommet. Vous le reconnaissez car il était dessiné dans le carnet de votre soeur. \nEn vous approchant un peu plus vous appercevez un des fragments du picto-mère. \nUne énigme se dresse devant vous, gravée dans la roche de la montagne, probablement par des prêtres dans le passé.\n")

    ascii_enigme()
    #print("En regroupant les pierres sacrées par 3, il en reste 2 ; par 5, il en reste 3 ; et elles sont moins de 30 : combien y a-t-il de pierres, sachant que leur nombre est pair ?")

    if gameState["culpabilité"] == False:
        print("Sophie tira sur votre manche, juste devant la porte du temple. \nÉcoute, j'ai remarqué un truc ! Les nombres qui laissent 3 quand on les range par paquets de 5, ils finissent toujours par 3 ou par 8. Regarde : 3, 8, 13, 18, 23, 28. \nMaintenant, teste-les un par un avec les paquets de 3... et n'oublie pas que les prêtres adorent les nombres pairs !")

    reponse_enigme: str = input("Donner votre réponse\n> ")

    while (reponse_enigme != "8") and (gameState["vie"] != 0): #on éxécute la boucle tant que la réponse n'est pas bonne ou que le joueur a encore de la vie
        if reponse_enigme != "8":
            print("Vous avez échoué, la malédiction de l'énigme vous frappe. Vous perdez", gameState["vie"] - 1 ,"Il vous reste", gameState["vie"], "points de vie.")
            gameState["vie"] = gameState["vie"] - 1
            reponse_enigme: str = input("Donner votre réponse\n> ")
            
    if reponse_enigme == "8":
        print("Vous avez réussi l'énigme !\n")



    if gameState["vie"] == 0: #on vérifie que à la fin de l'énigme, le joueur a encore de la vie
        passer_suite()
        res = -1
    else:
        print("1 - Prendre le fragment du picto-mère et retourner à la plage")
        choix: str = input("> ")
        if choix == "1":
            gameState["checkpoint_falaise"] = True
            gameState["fragment_picto_mere"] = gameState["fragment_picto_mere"] + 1
            passer_suite()
            res = 13 #retourne à la plage
        else:
            print("Choix invalide.")
            passer_suite()
            res = 17                  # on reste sur cette page

    return res
