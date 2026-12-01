def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    gameState: dict = {
        "nom": nom,
        "vie": 30,
        "vitesse": 11,
        "culpabilité": False,
        "vent_fort": False,
        "inventaire": [],
        "checkpoint_falaise": False,
        "checkpoint_foret": False,
        "checkpoint_ruine": False,
        "saignement": False
    }
    print(f"Bienvenue, {nom} ! Vitesse : {gameState['vitesse']}, Vie : {gameState['vie']}\n")
    return gameState
