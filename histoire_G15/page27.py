from OUTILS.combat import combat_nevron_sentinelle

def page27(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("Le Névron n'a pas aimé votre provocation et se met en position de combat. Vous vous préparez à l'affronter.")

    resultat_combat: bool = combat_nevron_sentinelle(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        res = 28
    elif resultat_combat == False:
        res = -1
    
    return res
