import random

nombre_max: int = 20  # le nombre mystère est entre 1 et nombre_max
essais_max: int = 5   # nombre max d'essais

def plus_ou_moins() -> bool:
    '''
    mini-jeu du plus ou moins : le vieux Névron choisit un nombre de coups de pinceau entre 1 et nombre_max, le joueur doit deviner. A chaque essai, il annonce si c'est plus ou moins.

    entrée : None
    sortie : bool (True si le joueur a trouvé, False sinon)
    '''
    res: bool = False #par défaut le joueur perd
    nombre_cache: int = random.randint(1, nombre_max) #le nombre de coups de pinceau choisi par le vieux Névron
    essais: int = 0#nombre d'essais

    print("Le vieux Névron pense à un nombre de coups de pinceau entre 1 et", nombre_max, ".")
    print("A chaque essai, il vous dit si c'est plus ou moins. Vous avez", essais_max, "essais.\n")

    while res == False and essais < essais_max: #la boucle s'arrête quand le joueur trouve ou n'a plus d'essais
        essai: str = input("Votre nombre (essai " + str(essais + 1) + " sur " + str(essais_max) + ") : \n>")
        if essai.isdigit() and 1 <= int(essai) <= nombre_max: #isdigit() renvoie False pour "abc", "-2", " " ect
            essais = essais + 1
            if int(essai) == nombre_cache:
                print("Vous avez reussi ! C'était bien", nombre_cache, ".")
                res = True
            elif int(essai) < nombre_cache:
                print("Plus ! Il vous reste", essais_max - essais, "essais.")
            else:
                print("Moins ! Il vous reste", essais_max - essais, "essais.")
        else:
            print("Choix invalide. Donnez un nombre entre 1 et", nombre_max)

    return res