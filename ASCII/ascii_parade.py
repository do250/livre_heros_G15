import os
import time
import random

LARGEUR_PISTE: int = 50
ROUGE: str = "\033[91m"
JAUNE: str = "\033[93m"
GRIS: str = "\033[90m"
CYAN: str = "\033[96m"
BLANC: str = "\033[97m"
RESET: str = "\033[0m"

LARGEUR_ECLAT: int = 41
HAUTEUR_ECLAT: int = 13

def effacer_ecran() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def placer(texte: str, colonne: int, caractere: str) -> str:
    res: str = texte[:colonne] + caractere + texte[colonne + 1:]
    return res

def eclair(colonne_max: int) -> None:
    if random.random() < 0.5:
        print(" " * random.randint(0, colonne_max) + CYAN + random.choice(["*", "+", "."]) + RESET)

def placer_coups() -> None:
    longueur: int = 0
    while longueur <= LARGEUR_PISTE:
        effacer_ecran()
        print(ROUGE + "-" * longueur + RESET)
        time.sleep(0.03)
        longueur = longueur + 2

def balayer(numero_passage: int) -> None:
    position: int = 0
    while position <= LARGEUR_PISTE:
        effacer_ecran()
        restant: int = int((LARGEUR_PISTE - position) * (3 - numero_passage) / 3)
        debut_poussiere: int = position - 8
        if debut_poussiere < 0:
            debut_poussiere = 0
        eclair(LARGEUR_PISTE)
        print(" " * position + CYAN + "*" + RESET)
        print(" " * debut_poussiere + GRIS + "." * (position - debut_poussiere) + RESET + ROUGE + "-" * restant + RESET)
        eclair(LARGEUR_PISTE)
        time.sleep(0.02)
        position = position + 2

def ascii_parade() -> None:
    os.system("")
    effacer_ecran()
    print(CYAN + "=============== LA PARADE ===============" + RESET)
    time.sleep(0.6)
    placer_coups()
    time.sleep(0.3)
    passage: int = 0
    while passage < 3:
        balayer(passage)
        passage = passage + 1
    effacer_ecran()

def ascii_clash() -> None:
    os.system("")
    couleurs: list = [BLANC, JAUNE, CYAN, ROUGE]
    centre_ligne: int = HAUTEUR_ECLAT // 2
    centre_col: int = LARGEUR_ECLAT // 2

    battement: int = 0
    while battement < 4:
        effacer_ecran()
        coeur: str = "o"
        couleur: str = JAUNE
        if battement % 2 == 1:
            coeur = "@"
            couleur = BLANC
        print("\n" * (centre_ligne - 1))
        print(" " * centre_col + couleur + coeur + RESET)
        time.sleep(0.3)
        battement = battement + 1

    rayon: int = 1
    while rayon <= 6:
        effacer_ecran()
        couleur: str = couleurs[rayon % len(couleurs)]
        eclair(LARGEUR_ECLAT)
        numero_ligne: int = 0
        while numero_ligne < HAUTEUR_ECLAT:
            ligne: str = " " * LARGEUR_ECLAT
            dv: int = numero_ligne - centre_ligne
            dv_abs: int = dv
            if dv < 0:
                dv_abs = -dv
            if dv_abs == 0:
                dc: int = 2
                while dc <= rayon * 2:
                    ligne = placer(ligne, centre_col - dc, "=")
                    ligne = placer(ligne, centre_col + dc, "=")
                    dc = dc + 2
                ligne = placer(ligne, centre_col, "@")
            elif dv_abs <= rayon:
                ligne = placer(ligne, centre_col, "|")
                dc: int = 2 * dv_abs
                if dv < 0:
                    ligne = placer(ligne, centre_col - dc, "\\")
                    ligne = placer(ligne, centre_col + dc, "/")
                else:
                    ligne = placer(ligne, centre_col - dc, "/")
                    ligne = placer(ligne, centre_col + dc, "\\")
            print(couleur + ligne + RESET)
            numero_ligne = numero_ligne + 1
        time.sleep(0.18)
        rayon = rayon + 1

    effacer_ecran()
    print(BLANC + "     *  +  *  +  *  +  *  +  *  +  *" + RESET)
    time.sleep(0.2)
    effacer_ecran()
    print(GRIS + "            .  .  ." + RESET)
    time.sleep(0.35)
    effacer_ecran()