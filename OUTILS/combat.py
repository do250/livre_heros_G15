import random
from OUTILS.parade import parade

chance_parade: int = 3  # 1 chance sur 3 qu'une attaque du Névron soit parable

PA_DEPART: int = 3 #PA (points d'action) au début de chaque combat
RECHARGE_PA: int = 2 # PA récupérés avec le choix "Recharger"

def choisir_attaque(gameState: dict, attaques: list) -> dict:
    '''
    affiche les attaques qu'on choisit et renvoie le dict associé

    entrée : attaques : list [{"nom": str, "degats": int, "cout": int}]
             gameState : dict {}
    sortie : dict {"nom": str, "degats": int, "cout": int}
    '''
    compteur: int = 0 #initialise un compteur qui permet de mettre un numéro devant chaque attaque
    while compteur < len(attaques): # len(attaques) permet de récupérer le nombre exact d'attaques dans nos 2 listes du début
        print(compteur + 1, "-", attaques[compteur]["nom"], "(", attaques[compteur]["degats"], "degats,", attaques[compteur]["cout"], "PA )") #on ajoute 1 au compteur pour que le premier numéro d'attaque ne soit pas 0
        compteur = compteur + 1

    res: dict = attaques[0] #on initialise res avec la première attaque de la liste
    saisie_valide: bool = False #on initialise une variable qui permet de savoir si la saisie du joueur est valide ou non (si le joueur a bien choisi un numéro d'attaque)
    while saisie_valide == False:
        numero: str = input("Votre attaque (numéro) : ")
        if numero.isdigit() and 1 <= int(numero) <= len(attaques): #isdigit() permet de vérifier si la saisie est un chiffre (renvoie False pour "abc", "-2", " " etc...), et on vérifie que le chiffre est bien compris entre 1 et le nombre d'attaques 
            if gameState["PA"] >= attaques[int(numero) - 1]["cout"]: #on vérifie que le joueur a assez de PA
                saisie_valide = True #si la saisie est valide, on met la variable à True pour sortir de la boucle while
                res = attaques[int(numero) - 1] #on soustrait 1 au compteur pour retrouver le bon numéro (car on avait ajouté +1 juste avant) (la liste commence à 0 alors que l'affichage commence à 1)
            else:
                print("Pas assez de PA pour cette attaque (il vous reste", gameState["PA"], "PA).")
        else:
            print("Choix invalide. Entrez un numéro entre 1 et", len(attaques))
    return res
    

def attaquer(gameState: dict, monstre: dict, attaques: list, portee: str) -> None:
    '''
    on attaque en prenant en compte la faiblesse de l'adversaire (la portée)

    entrée : gameState : dict {}
             monstre : dict {"nom": str, "vie": int, "force": int, "vitesse": int, "portee_faible": str}
             attaques : list [{"nom": str, "degats": int}]
             portee : str ("proche" ou "loin")
    sortie : None
    '''
    attaque: dict = choisir_attaque(gameState, attaques) #on récupère l'attaque choisie par le joueur
    
    gameState["PA"] = gameState["PA"] - attaque["cout"]
    print("Vous dépensez", attaque["cout"], "PA. Il vous reste", gameState["PA"], "PA.")

    degats: int = attaque["degats"] #on récupère la valeur de dégâts de l'attaque qui est stockée dans nos 2 listes du début (attaques est une liste, on lui donne la valeur d'une des 2 listes dans la fonction tour_joueur)
    degats = degats + gameState["bonus_degats"] #on ajoute le bonus permanent donné par les objets utilisés (cf utiliser_objet)
    
    if gameState["bonus_degats"] > 0:
        print("Votre bonus de dégâts s'applique : +", gameState["bonus_degats"])
    if monstre["portee_faible"] == portee:
        print( monstre["nom"], "est faible a cette distance.")
        degats = degats*2
    monstre["vie"] = monstre["vie"] - degats
    print("Votre", attaque["nom"], "inflige", degats, "dégats a", monstre["nom"], ". Il lui reste", monstre["vie"], "points de vie.")


def utiliser_objet(gameState: dict) -> None:
    '''
    ouvre l'inventaire et utilise l'objet choisi
    Chaque effet est une clé de l'objet : un objet peut avoir un ou plusieurs effets
        "soin"    : rend des points de vie
        "degats"  : augmente de facon permanente les dégâts de toutes les attaques
        "vitesse" : augmente de facon permanente la vitesse 

    entrée : gameState : dict {}
    sortie : None
    '''
    if len(gameState["inventaire"]) == 0: #len(inventaire) permet de savoir si le joueur a au moins un objet
        print("Votre inventaire est vide.")
    else:
        compteur: int = 0#initialise un compteur qui permet de mettre un numéro devant chaque objet dans l'inventaire
        while compteur < len(gameState["inventaire"]):
            print(compteur + 1, "-", gameState["inventaire"][compteur]["nom"])
            compteur = compteur + 1 #on ajoute 1 au compteur pour que le premier numéro d'objet ne soit pas 0
        numero: str = input("Quel objet utiliser (numéro) : ") 
        if numero.isdigit() and 1 <= int(numero) <= len(gameState["inventaire"]): #isdigit() permet de vérifier si la saisie est un chiffre (renvoie False pour "abc", "-2", " " etc...), et on vérifie que le numéro est bien compris entre 1 et le nombre d'objets dans l'inventaire
            objet: dict = gameState["inventaire"][int(numero) - 1] #on soustrait 1 car la liste commence à 0 alors que l'affichage commence à 1
            effet: bool = False #on initialise une variable qui permet de savoir si l'objet a eu un effet ou non (si l'objet n'a pas d'effet connu on prévient le joueur) (cela permet d'ajouter des objets qui ne servent a rien)
            if "soin" in objet: #effet 1 : rend des points de vie
                gameState["vie"] = gameState["vie"] + objet["soin"]
                if gameState["vie"] > gameState["vie_max"]: #on ne peut pas dépasser la vie maximale du personnage
                    gameState["vie"] = gameState["vie_max"]
                print("Vous utilisez", objet["nom"], ". Vous récupérez", objet["soin"], "points de vie. Il vous reste", gameState["vie"], "points de vie.")
                effet = True
            if "degats" in objet: #effet 2 : bonus permanent de dégâts
                gameState["bonus_degats"] = gameState["bonus_degats"] + objet["degats"]
                print("Vous utilisez", objet["nom"], ". Toutes vos attaques infligeront désormais", objet["degats"], "dégats de plus.")
                effet = True
            if "vitesse" in objet: #effet 3 : bonus permanent de vitesse
                gameState["vitesse"] = gameState["vitesse"] + objet["vitesse"]
                print("Vous utilisez", objet["nom"], ". Votre vitesse passe à", gameState["vitesse"], ".")
                effet = True
            if effet == False:
                print("Vous utilisez", objet["nom"], ". Rien ne se passe.")

            gameState["inventaire"].pop(int(numero) - 1) #pop() permet de supprimer l'objet utilisé de l'inventaire, on soustrait 1 pour retrouver le bon numéro (car on avait ajouté +1 juste avant)
        else:
            print("Choix invalide, votre tour est gâché !")


def tour_joueur(gameState: dict, monstre: dict) -> None:
    '''
    tour du joueur, il choisit quelle attaque utiliser

    entrée : gameState : dict {}
             monstre : dict {"nom": str, "vie": int, "force": int, "vitesse": int, "portee_faible": str}
    sortie : None
    '''
    if gameState["vie"] > 0:
        print("--- Que voulez vous faire ? ---")
        print("1 : Attaquer de loin")
        print("2 : Attaquer de près")
        print("3 : Utiliser un objet")
        print("4 : Recharger ( +", RECHARGE_PA, "PA )")
        choix: str = input("Votre choix :")
        if choix == "1":
            attaquer(gameState, monstre, gameState["attaques_loin"], "loin") #donne les valeurs que la fonction attaquer va prendre, dans ce cas là elle prendra la liste d'attaque loin
        elif choix == "2":
            attaquer(gameState, monstre, gameState["attaques_proche"], "proche")#donne les valeurs que la fonction attaquer va prendre, dans ce cas là elle prendra la liste d'attaque proche
        elif choix == "3":
            utiliser_objet(gameState)
        elif choix == "4":
            gameState["PA"] = gameState["PA"] + RECHARGE_PA #le joueur récupère des PA (points d'actions) au lieu d'attaquer
            print("Vous vous concentrez. Vous avez maintenant", gameState["PA"], "PA.")
        else:
            print("Choix inconnu, votre tour est gâché !")


def tour_nevron(gameState: dict, monstre: dict) -> None:
    '''
    tour du monstre, il joue tout seul

    entrée : gameState : dict {}
             monstre : dict {"nom": str, "vie": int, "force": int, "vitesse": int, "portee_faible": str}
    sortie : None
    '''
    if monstre["vie"] > 0:
        tirage: int = random.randint(1, chance_parade) # génération d'un nombre aléatoire entre 1 et chance_parade
        if tirage == 1: #si la valeur tirée est égale à 1, alors l'attaque est parable
            print(monstre["nom"], "prépare une attaque que vous pouvez parer !")
            reussite: bool = parade(gameState)# on lance la fonction parade
            if reussite == True:
                print("Vous parez l'attaque : vous ne subissez aucun dégât !")
            else:
                gameState["vie"] = gameState["vie"] - monstre["force"]
                print(monstre["nom"], "vous attaque de", monstre["force"], "dégats. Il vous reste",gameState["vie"], "points de vie.")
        else:# attaque normale impossible à parer
            gameState["vie"] = gameState["vie"] - monstre["force"]
            print(monstre["nom"], "vous attaque de", monstre["force"], "dégats. Il vous reste",gameState["vie"], "points de vie.")


def combat(gameState: dict, monstre: dict) -> bool:
    '''
    Combat entre le héros et un monstre. Retourne True si le héros gagne, False s'il perd.
    
    entrée : gameState : dict {}
             monstre : dict {"nom": str, "vie": int, "force": int, "vitesse": int, "portee_faible": str}
    sortie : bool
    '''
    res: bool = False
    gameState["PA"] = PA_DEPART #au début de chaque combat on a les PA de départ
    print("Le combat commence ! Vous avez", gameState["PA"], "PA (points d'action), chaque attaque consomme des PA.")

    while gameState["vie"] > 0 and monstre["vie"] > 0: #on regarde si le joueur et le monstre ont encore de la vie, sinon le combat s'arrête
        if gameState["vitesse"] >= monstre["vitesse"]:
            tour_joueur(gameState, monstre)
            tour_nevron(gameState, monstre)
        else:
            tour_nevron(gameState, monstre)
            tour_joueur(gameState, monstre)
    if gameState["vie"] > 0 and monstre["vie"] <= 0: #la condition s'éxécute quand le while n'est plus actif donc si le joueur n'a plus de vie alors le res reste égale à False, mais si c'est le monstre qui n'a plus de vie alors le res devient True
        res = True
    return res



def combat_nevron_classique(gameState: dict) -> bool:
    """Combat contre un névron (monstre). Retourne True si le héros gagne."""
    monstre: dict = {"nom": "Névron", "vie": 20, "force": 3, "vitesse": 5, "portee_faible": "proche"}
    res: bool = combat(gameState, monstre)
    return res

def combat_nevron_sentinelle(gameState: dict) -> bool:
    """Combat contre un névron (monstre). Retourne True si le héros gagne."""
    monstre: dict = {"nom": "Névron Sentinelle", "vie": 35, "force": 6, "vitesse": 10, "portee_faible": "loin"}
    res: bool = combat(gameState, monstre)
    return res

def combat_nevron_gardien(gameState: dict) -> bool:
    """Combat contre un névron (monstre). Retourne True si le héros gagne."""
    monstre: dict = {"nom": "Névron Gardien", "vie": 45, "force": 8, "vitesse": 15,"portee_faible": "proche"}
    res: bool = combat(gameState, monstre)
    return res

def combat_broyeur_toiles(gameState: dict) -> bool:
    """Combat contre un névron (monstre). Retourne True si le héros gagne."""
    monstre: dict = {"nom": "Broyeur de Toiles", "vie": 60, "force": 10, "vitesse": 14,"portee_faible": "loin"}
    res: bool = combat(gameState, monstre)
    return res





def combat_peintresse(gameState: dict) -> bool:
    """Combat contre la Peintresse (boss final). Retourne True si le héros gagne."""
    monstre: dict = {"nom": "La Peintresse", "vie": 80, "force": 12, "vitesse": 16, "portee_faible": "proche"}
    res: bool = combat(gameState, monstre)
    return res

def combat_peintresse_enragee(gameState: dict) -> bool:
    """Combat contre la Peintresse (boss final). Retourne True si le héros gagne."""
    monstre: dict = {"nom": "La Peintresse", "vie": 100, "force": 15, "vitesse": 100, "portee_faible": "proche"}
    res: bool = combat(gameState, monstre)
    return res

def combat_peintresse_enragee_aveugle(gameState: dict) -> bool:
    """Combat contre la Peintresse (boss final). Retourne True si le héros gagne."""
    monstre: dict = {"nom": "La Peintresse", "vie": 100, "force": 15, "vitesse": 1, "portee_faible": "proche"}
    res: bool = combat(gameState, monstre)
    return res