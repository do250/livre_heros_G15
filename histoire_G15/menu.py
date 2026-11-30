def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    gameState: dict = {
        "nom": nom,
        "vie": 30,
        "vitesse": 10,
        "culpabilité": False,
        "vent_fort": False,
        "inventaire": [],
        "checkpoint_falaise": False,
        "checkpoint_foret": False,
        "checkpoint_ruine": False
    }
    print(f"Bienvenue, {nom} ! Force : {gameState['force']}, Vie : {gameState['vie']}\n")
    return gameState
