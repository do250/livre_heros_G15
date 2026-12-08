def effacer(): #on utilise cette fonction pour simuler l'affichage d'un nouveau terminal pour chaque page
    print("\n" *100) #on affiche 100 lignes vides


def passer_suite(): # le joueur appuie sur une touche pour continuer l'histoire (cela lui laisse le temps de lire si il a besoin)
    input("\033[0;37m(Entrée)\033[0m") #on utilise les code ANSI, ce sont des codes (incluent dans python) qui permettent de changer la couleur d'un texte dans notre cas à nous "\033[0;37mtexte\033[0m" permet de changer la couleur en gris clair