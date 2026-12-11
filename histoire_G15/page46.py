from OUTILS.combat import combat_peintresse
from OUTILS.combat import combat_peintresse_enragee
from OUTILS.combat import combat_peintresse_enragee_aveugle
from OUTILS.parade import parade
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page46(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Vous continuez vers le coeur de l'Atelier. \nLa Peintresse lève son long pinceau long et peint un trait immense qui traverse tout l'atelier. \nL'attaque est lente et vous pouvez la parer !\n")

    reussite: bool = parade(gameState)
    if reussite == True:
        print("Vous parez le coup et son propre trait vous sert d'ouverture !")
        gameState["bonus_degats"] = gameState["bonus_degats"] + 3
        print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
    else:
        print("Le trait peint vous traverse. Votre bras gauche devient de la peinture !")
        gameState["vie"] = gameState["vie"] - 5
        print("Vous perdez 5 points de vie. Il vous reste", gameState["vie"], "points de vie.")



    if gameState["vie"] <= 0:
        passer_suite()
        res = -1

    else:
        if gameState["culpabilité"] == False:
            print("\nSophie lance elle aussi des coups de pinceau à vos côtés.\n")

        if gameState["tissu_arrache"] == True:
            resultat_combat: bool = combat_peintresse_enragee(gameState)
            if resultat_combat == True:
                print("\nLa Peintresse tombe à genoux devant sa toile-mère. Son pinceau roule sur le sol... \n« Tant d'années... et tout s'efface comme ça... »")
                passer_suite()
                res = 47
            elif resultat_combat == False:
                passer_suite()
                res = -1

        elif gameState["toile_detruite"] == True:
            resultat_combat: bool = combat_peintresse_enragee_aveugle(gameState)
            if resultat_combat == True:
                print("\nLa Peintresse tombe à genoux devant sa toile-mère. Son pinceau roule sur le sol... \n« Tant d'années... et tout s'efface comme ça... »")
                passer_suite()
                res = 47
            elif resultat_combat == False:
                passer_suite()
                res = -1

        else:
            resultat_combat: bool = combat_peintresse(gameState)
            if resultat_combat == True:
                print("\nLa Peintresse tombe à genoux devant sa toile-mère. Son pinceau roule sur le sol... \n« Tant d'années... et tout s'efface comme ça... »")
                passer_suite()
                res = 47
            elif resultat_combat == False:
                passer_suite()
                res = -1

    return res