import random
import time
from ASCII.ascii_parade import ascii_parade
from ASCII.ascii_parade import ascii_clash

liste_coups: list = ["-", "o", "*", "+"]  # les 4 coups de pinceau possibles
temps_parade: float = 5.0  # temps maximum (en secondes) pour écrire la parade

def parade(gameState: dict) -> bool:
    '''
    permet de renvoyer l'attaque d'un monstre si le joueur tape la bonne séquence de texte dans le temps imparti (on parle ici de coups de pinceau)

    entrée : gameState : dict {}
    sortie : bool (True = parade réussie, False = parade manquée)
    '''
    res: bool = False #la parade est ratée par défaut
    coups: list = [] #séquence à mémoriser
    compteur: int = 0 #compteur pour générer la séquence de coups
    
    while compteur < 3:# le monstre attaque avec 3 coups
        coups = coups + [random.choice(liste_coups)]  #ajoute les coups au hasard
        compteur = compteur + 1
        
    sequence: str = "" #on va stocker la séquence de coups dans une chaîne de caractères pour l'afficher au joueur
    compteur = 0 #on réutilise le compteur pour afficher la séquence (les 2 compteurs sont indépendants c'est juste pour ne pas créer une nouvelle variable)
    
    while compteur < len(coups):
        sequence = sequence + coups[compteur] #on ajoute le coup dans la séquence
        compteur = compteur + 1
    
    print("Le Névron attaque !")
    print(sequence) #on affiche la séquence de coups à mémoriser

    print("Mémorisez bien la séquence, puis appuyez sur une touche pour lancer la parade.")
    input("> ")# le joueur lance la parade quand il a mémorisé

    print("\n" * 100) #on ajoute 100 lignes vides pour faire disparaître tout le texte précédent de l'écran et que le joueur ne puisse pas tricher en regardant la séquence
    ascii_parade()
    print("La Gomme passe sur l'écran. Vous devez reproduire la séquence de coups de pinceau pour parer l'attaque !")

    print("Vite ! Vous avez", temps_parade, "secondes pour parer !")
    debut: float = time.time()# heure au moment où le chrono démarre

    reponse: str = input("Reproduisez la séquence (SANS ESPACES, ex: o*-): ")

    fin: float = time.time() #heure dès que le joueur a validé
    ascii_clash()
    duree: float = fin - debut #temps réellement passé à écrire
    print("Temps :", round(duree, 1), "secondes.") #round(duree) permet d'arrondir le chiffre à l'unité, round(duree, 1) permet d'arrondir à 1 chiffre après la virgule

    if duree <= temps_parade and reponse == sequence: #si le joueur a tapé la bonne séquence dans le temps imparti
        print("PARADE PARFAITE ! L'attaque est repoussée au dernier moment.")
        res = True
    elif duree > temps_parade:#si le joueur a mis trop de temps à taper la séquence
        print("Trop lent ! L'attaque arrive avant la fin de votre parade.")
    else:
        print("Parade manquée ! Vous encaissez l'attaque de pleine force.")

    return res