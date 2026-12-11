from OUTILS.parade import parade
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page47(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("La Peintresse semble souffri. L'atelier s'éteint autour d'elle. \nMais sa main trouve encore la force de prendre un pinceau.\n")

    if gameState["culpabilité"] == False:
        print("Elle ne vous vise pas. Elle peint un trait vers Sophie. \n« Si je ne peux plus peindre... je gommerai ! »\n")

        reussite: bool = parade(gameState)
        if reussite == True:
            print("Vous parez le dernier coup de pinceau, et le bras de la Peintresse retombe. \nSophie est saine et sauve.")
            passer_suite()
            res = 48
        else:
            print("Le trait traverse votre parade et touche Sophie ! \nElle n'a pas le temps de crier. Ses yeux, ses mains, puis puis son corps perdent leurs couleurs. \nIl ne reste d'elle qu'une tache blanche sur le sol, et son carnet ouvert sur une page à moitié peinte.")
            gameState["sophie_gommee"] = True
            gameState["culpabilité"] = True
            passer_suite()
            res = 48
    else: 
        print("Son pinceau trace un dernier trait dans le vide. \nElle peint le visage d'une petite fille que personne ne reconnaîtra jamais. \nLe pinceau tombe sans bruit.")
        passer_suite()
        res = 48

    return res