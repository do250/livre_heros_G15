from OUTILS.combat import combat_nevron_gardien
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page33(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Le Névron avance en écrasant les toiles sous ses pas. Vous engagez le combat.")

    resultat_combat: bool = combat_nevron_gardien(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat. Dans les débris du Névron vous trouvez une lettre scellée. Elle semble être signée par un membre de l'Expédition 0.")
        print("« À celui qui lira ceci : nous avons compris. Les trois fragments reformaient le picto-mère, et le picto-mère mène à l'Atelier. La Peintresse ne peint pas pour détruire : elle peint pour se souvenir. Priez pour que vous n'ayez jamais à la rencontrer. »")
        print("Après avoir lu cela, un élant incontrolable vous emmène vers la toile déchirée ! Vous traversez la toile. Le monde peint vous aspire, puis vous recrache au milieu de l'atelier de l'apprenti.")
        passer_suite()
        res = 34
    elif resultat_combat == False:
        passer_suite()
        res = -1

    return res