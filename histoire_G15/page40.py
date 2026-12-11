from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page40(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("L'atelier s'ouvre devant vous. \nAu centre brille la toile-mère, c'est de la que vient la peinture du continent. \nEt surtout c'est de la que vient la Gomme.\n")

    if gameState["tissu_arrache"] == True:
        print("Le tissu arraché tire votre main, comme un fil, il vous guide vers le bon chemin. \nL'épreuve d'entrée est évité grace à lui. \nMais quelque part, un pinceau vient de s'arrêter de peindre. \nElle vous attend...")
        passer_suite()
        res = 42
    elif gameState["toile_detruite"] == True:
        print("L'atelier est silencieux. Trop silencieux... \nLa Peintresse est aveuglée et ne sait plus où vous êtes. \nLes couloirs semblent abandonnés.")
        passer_suite()
        res = 42
    else:
        print("Personne ne sait que vous êtes venus. \nMais l'entrée du grand atelier est fermée par un mur de toiles. \nC'est le labyrinthe de toile de la Peintresse !")
        passer_suite()
        res = 41

    return res