from OUTILS.confort_de_jeu import effacer

def page50(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    if gameState["culpabilité"] == False:
        print("La Peintresse pose un tablier sur les épaules de Sophie, et elle commence a peindre, comme aveuglée. Une falaise, un port, une plage, Illumis... \nSophie ne vous regarde pas partir.\n")
        print("Vous revenez à la plage seul. La Gomme s'est arrêtée. C'est ce qu'on vous avait promis.\n")
    else:
        print("La Peintresse commence à peindre Sophie. \nElle semble être plus jeune, plus calme, plus tendre, plus silencieuse... plus lointaine... plus vide ? \nEst ce vraiment la vraie Sophie...\n")

    print("\n=== FIN — Le Marché ===")
    res = 0

    return res