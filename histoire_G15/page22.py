from OUTILS.combat import combat_nevron_sentinelle

def page22(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("En arrivant dans la clairière, vous apercevez un Névron qui semble vous attendre. Il se met en position de combat.")

    resultat_combat: bool = combat_nevron_sentinelle(gameState)
    if resultat_combat == True:
        print("Vous remportez le combat et poursuivez.")
        res = 23
    elif resultat_combat == False:
        res = -1
    
    return res
