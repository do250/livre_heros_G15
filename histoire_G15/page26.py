from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page26(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Votre chemin se poursuit, vous arrivez devant une statue étrange. \nElle semble représenter un ancien héros d'Illumis, mais son visage est effacé par le temps. \nDerrière la statue vous appercevez un Névron qui semble vous ignorer.")
    
    if gameState["culpabilité"] == False:
        print("Votre soeur vous déconseille très fortement de le provoquer.")

    print("1 - Le provoquer   2 - Le laisser tranquille")
    choix: str = input("> ")

    if choix == "1":
        passer_suite()
        res = 27
    elif choix == "2":
        passer_suite()
        res = 28
    else:
        print("Choix invalide.")
        passer_suite()
        res = 26                 # on reste sur cette page

    return res 
