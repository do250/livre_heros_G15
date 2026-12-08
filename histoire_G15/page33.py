from OUTILS.combat import combat_nevron_gardien
from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page33(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("Le Névron avance en écrasant les toiles sous ses pas. \nVous engagez le combat.")

    resultat_combat: bool = combat_nevron_gardien(gameState)
    if resultat_combat == True:
        print("\nVous remportez le combat. \nDans les débris du Névron vous trouvez une lettre scellée. \nElle semble être signée par un membre de l'Expédition 0.\n")
        print("« À celui qui lira ceci : nous avons compris. Les trois fragments reformaient le picto-mère, et le picto-mère mène à l'Atelier. La Peintresse ne peint pas pour détruire : elle peint pour se souvenir. Priez pour que vous n'ayez jamais à la rencontrer. »\n")
        print("Après avoir lu cela, un élant incontrolable vous emmène vers la toile déchirée ! \nVous traversez la toile ! Le monde peint vous aspire, puis vous recrache au milieu de l'atelier de l'apprenti.")
        passer_suite()
        res = 34
    elif resultat_combat == False:
        passer_suite()
        res = -1

    return res