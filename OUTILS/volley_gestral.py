# Contexte : les Gestrals sont des créatures innofensives elles sont présentes dans l'histoire, ce ne sont pas des ennemis, ici on vient juste jouer au volley avec eux

import random
from ASCII.ascii_volley import ascii_volley
from ASCII.ascii_volley import ascii_coup_gagne
from ASCII.ascii_volley import ascii_coup_perdu
from ASCII.ascii_volley import ascii_coup_nul

choix_possible: list = ["Smash", "Amortie", "Contre"]
points_victoire: int = 3  # le premier à 3 points gagne le match

def choisir_coup() -> int:
    '''
    Demande au joueur de choisir un coup de volley parmi les 3 possibles (Smash, Amortie, Contre) et renvoie le numéro du coup choisi (0, 1 ou 2)

    entrée : None
    sortie : int(0, 1, 2) en fonction du coup choisi (0 = Smash, 1 = Amortie, 2 = Contre)
    '''
    res: int = 0 #valeur par défaut, on va la remplacer par la valeur choisie par le joueur
    saisie_valide: bool = False

    print("1 - Smash (bat l'Amortie)")
    print("2 - Amortie (bat le Contre)")
    print("3 - Contre (bat le Smash)")

    while saisie_valide == False: #on redemande tant que la saisie est invalide, on veut un entier entre 1 et 3
        numero: str = input("Votre coup (numéro) : ")
        if (numero.isdigit()) and (1 <= int(numero) <= len(choix_possible)): ##isdigit() permet de vérifier si la saisie est un chiffre (renvoie False pour "abc", "-2", " " etc...), on vérifie aussi que le chiffre est compris entre 1 et le nombre de coups possibles int(numero) permet de transformer la saisie (qui est une chaîne de caractères) en entier
            saisie_valide = True
            res = int(numero) - 1 # on soustrait 1 car l'affichage commence à 1 alors que la liste commence à 0
        else:
            print("Choix invalide. Entrez un numéro entre 1 et", len(choix_possible))
    return res


def volley_gestral(gameState: dict) -> bool:
    '''
    simule un match de volley contre un gestral

    entrée : gameState : dict {}
    sortie : bool (True si le joueur gagne, False sinon)
    '''
    res: bool = False #par défaut le joueur perd le match
    score_joueur: int = 0
    score_gestral: int = 0

    ascii_volley()

    while (score_joueur < points_victoire) and (score_gestral < points_victoire): #on vérifie que le gestral n'a pas encore gagné et que le joueur n'a pas encore gagné
        print("--- Score : vous", score_joueur, "-", score_gestral, "Gestral ---")

        coup_joueur: int = choisir_coup() #on choisit le coup grace à la fonction choisir_coup()
        coup_gestral: int = random.randint(0, 2) #on génère un nombre aléatoire entre 0 et 2 pour le coup du gestral

        print("Le Gestral joue :", choix_possible[coup_gestral]) #avec le nombre coup_gestral qu'on a généré, on affiche le coup du gestral

        if coup_joueur == coup_gestral:
            ascii_coup_nul()
            print("Échange nul, on rejoue !")
        elif coup_joueur == 0 and coup_gestral == 1:
            ascii_coup_gagne()
            print("Votre Smash écrase l'Amortie du Gestral : point pour vous !")
            score_joueur = score_joueur + 1
        elif coup_joueur == 1 and coup_gestral == 2:
            ascii_coup_gagne()
            print("Votre Amortie passe le Contre du Gestral : point pour vous !")
            score_joueur = score_joueur + 1
        elif coup_joueur == 2 and coup_gestral == 0:
            ascii_coup_gagne()
            print("Votre Contre arrête le Smash du Gestral : point pour vous !")
            score_joueur = score_joueur + 1
        else:
            ascii_coup_perdu()
            print("Point pour le Gestral :", choix_possible[coup_gestral], "bat", choix_possible[coup_joueur], "!")
            score_gestral = score_gestral + 1

    if score_joueur == points_victoire: #le match est fini quand on a atteint le nombre de points de victoire (points_victoire)
        print("VICTOIRE ! Le Gestral vous serre la main !")
        res = True
    else:
        print("Le Gestral lève les bras : VICTOIRE du Gestral !")
    return res
    