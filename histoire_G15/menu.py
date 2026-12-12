#DEBUT TEST
from OUTILS.volley_gestral import volley_gestral
from OUTILS.parade import parade
#FIN TEST

def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    gameState: dict = {
        "nom": nom,
        "vie": 40,
        "vie_max": 40,
        "vitesse": 15,
        "bonus_degats": 0,
        "inventaire": [{"nom": "picto de guérison", "soin": 10}],
        "culpabilité": False, #permet de savoir si votre soeur vous accompagne ou non dans l'aventure (False si elle est présente, True si elle n'est pas présente)
        "vent_fort": False, #cf page15
        "checkpoint_falaise": False, #permet de savoir si le joueur a déjà atteint le checkpoint de la falaise (afin de ne pas lui faire revivre la scène)
        "checkpoint_foret": False, #permet de savoir si le joueur a déjà atteint le checkpoint de la forêt (afin de ne pas lui faire revivre la scène)
        "checkpoint_ruine": False, #permet de savoir si le joueur a déjà atteint le checkpoint de la ruine (afin de ne pas lui faire revivre la scène)
        "fragment_picto_mere": 0, #permet de savoir combien de fragments du picto-mère le joueur a récupéré
        "indice_atelier" : False,
        "tissu_arrache" : False,
        "toile_detruite": False,
        "toile_sophie_touchee": False,
        "sophie_gommee" : False,
        "attaques_proche": [{"nom": "Percée", "degats": 4, "cout": 1}, {"nom": "Foulée Vive", "degats": 8, "cout": 2}], #liste de dictionnaire, chaque dictionnaire représente une attaque
        "attaques_loin": [{"nom": "Saccage", "degats": 4, "cout": 1}, {"nom": "Stendhal", "degats": 8, "cout": 2}], #liste de dictionnaire, chaque dictionnaire représente une attaque
        "PA": 3 #points d'action pour les attaques, remis a 3 au debut de chaque combat
    }
    print(f"Bienvenue, {nom} ! Vitesse : {gameState['vitesse']}, Vie : {gameState['vie']}\n")

    #DEBUT TEST
    parade(gameState) 
    #FIN TEST

    input("\033[0;37m(Appuyer sur Entrée pour continuer)\033[0m") #explication cf OUTILS/confort_de_jeu.py
    return gameState
