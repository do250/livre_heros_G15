import os
import time
import random

LARGEUR_TERRAIN: int = 50
FILET: int = 25
LIGNE_FILET_HAUT: int = 3
LIGNE_SOL: int = 9
COLONNE_GAUCHE: int = 2
COLONNE_DROITE: int = 46
JAUNE: str = "\033[93m"
CYAN: str = "\033[96m"
BLANC: str = "\033[97m"
ROUGE: str = "\033[91m"
GRIS: str = "\033[90m"
RESET: str = "\033[0m"

def effacer_ecran() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def placer(texte: str, colonne: int, caractere: str) -> str:
    res: str = texte[:colonne] + caractere + texte[colonne + 1:]
    return res

def dessiner_frame(titre: str, ligne_balle: int, colonne_balle: int, lignes_trail: list, colonnes_trail: list) -> None:
    effacer_ecran()
    print(BLANC + titre + RESET)
    numero_ligne: int = 0
    while numero_ligne < LIGNE_SOL:
        ligne: str = " " * LARGEUR_TERRAIN
        if numero_ligne >= LIGNE_FILET_HAUT:
            ligne = placer(ligne, FILET, "|")
        index: int = 0
        while index < len(lignes_trail):
            if lignes_trail[index] == numero_ligne:
                ligne = placer(ligne, colonnes_trail[index], "·")
            index = index + 1
        if numero_ligne == ligne_balle:
            ligne = placer(ligne, colonne_balle, "●")
        if numero_ligne == ligne_balle:
            print(JAUNE + ligne + RESET)
        else:
            print(BLANC + ligne + RESET)
        numero_ligne = numero_ligne + 1
    print(CYAN + " \\o/" + RESET + " " * (COLONNE_DROITE - 5) + JAUNE + "\\o/" + RESET)
    print(CYAN + " / \\" + RESET + " " * (COLONNE_DROITE - 5) + JAUNE + "/ \\" + RESET)
    print(GRIS + placer("▄" * LARGEUR_TERRAIN, colonne_balle, "▒") + RESET)

def impact(ligne_balle: int, colonne_balle: int) -> None:
    dessiner_frame("", ligne_balle, colonne_balle, [], [])
    print(" " * max(0, colonne_balle - 2) + ROUGE + "PAF !" + RESET)
    time.sleep(0.25)

def voler(depart: int, arrivee: int, titre: str) -> None:
    total: int = 24
    hauteur_max: int = random.randint(4, 8)
    t: int = 0
    lignes_trail: list = []
    colonnes_trail: list = []

    while t <= total:
        colonne: int = depart + (arrivee - depart) * t // total
        altitude: int = hauteur_max * 4 * t * (total - t) // (total * total)
        ligne_balle: int = LIGNE_SOL - 1 - altitude
        dessiner_frame(titre, ligne_balle, colonne, lignes_trail, colonnes_trail)
        lignes_trail = lignes_trail + [ligne_balle]
        colonnes_trail = colonnes_trail + [colonne]
        if len(lignes_trail) > 5:
            lignes_trail = lignes_trail[1:]
            colonnes_trail = colonnes_trail[1:]
        time.sleep(0.035)
        t = t + 1

    impact(LIGNE_SOL - 1, arrivee)

def tomber(colonne: int, titre: str) -> None:
    ligne: int = LIGNE_FILET_HAUT
    while ligne <= LIGNE_SOL - 1:
        dessiner_frame(titre, ligne, colonne, [], [])
        time.sleep(0.05)
        ligne = ligne + 1

def ascii_volley() -> None:
    os.system("")
    effacer_ecran()
    print(BLANC + "╔══════════════════════════╗" + RESET)
    print(BLANC + "║   VOLLEY  vs  GESTRAL    ║" + RESET)
    print(BLANC + "╚══════════════════════════╝" + RESET)
    time.sleep(0.8)
    voler(COLONNE_GAUCHE, COLONNE_DROITE, "Échauffement !")
    voler(COLONNE_DROITE, COLONNE_GAUCHE, "Échauffement !")
    print(JAUNE + "C'EST PARTI POUR LE MATCH !" + RESET)
    time.sleep(0.8)
    effacer_ecran()

def ascii_coup_gagne() -> None:
    voler(COLONNE_GAUCHE, COLONNE_DROITE, "À vous de jouer !")

def ascii_coup_perdu() -> None:
    voler(COLONNE_DROITE, COLONNE_GAUCHE, "Au Gestral !")

def ascii_coup_nul() -> None:
    voler(COLONNE_GAUCHE, FILET - 2, "À vous de jouer !")
    tomber(FILET - 2, "À vous de jouer !")