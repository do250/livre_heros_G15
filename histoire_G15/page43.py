from OUTILS.parade import parade
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page43(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("La galerie débouche sur le salon du grand atelier. \nUne porte immense, peinte en bois mène à la toile-mère.\n")

    if gameState["tissu_arrache"] == True:#la Peintresse était prévenue, c'est l'embuscade cf page39
        print("La porte s'ouvre d'elle-même... et des toiles tombent du plafond ! \nElle vous attendait. Une toile géante se jette sur vous ! Ses bords sont tranchants comme des couteaux !\n")

        reussite: bool = parade(gameState)
        if reussite == True:
            print("Vous parez la chute des toiles. \nElles se déchirent contre le sol, furieuses d'avoir raté leur attaque.")
            passer_suite()
            res = 44
        else:
            print("Les toiles vous coupent avant que vous ne reculiez !")
            gameState["vie"] = gameState["vie"] - 4
            print("Vous perdez 4 points de vie. Il vous reste", gameState["vie"], "points de vie.")
            if gameState["vie"] <= 0:
                passer_suite()
                res = -1
            else:
                passer_suite()
                res = 44
    elif gameState["toile_detruite"] == True: #la Peintresse est en rage mais elle ne sait pas où vous êtes cf page39
        print("De l'autre côté de la porte, vous l'entendez. Elle appelle ses toiles, elle hurle des noms. \nElle ne sait pas encore que vous êtes là. Mais il faut passer maintenant.")
        passer_suite()
        res = 44
    else: #discrétion totale cf page39
        print("Derrière la porte, un pinceau peint une toile. \nElle ne vous a pas entendus.")
        passer_suite()
        res = 44

    return res