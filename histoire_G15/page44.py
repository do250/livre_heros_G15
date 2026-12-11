from OUTILS.confort_de_jeu import effacer
from OUTILS.confort_de_jeu import passer_suite

def page44(gameState: dict) -> int:
    effacer()
    res: int = -2                     # par défaut : cas non prévu

    print("La porte s'ouvre sur le grand atelier. \nLa toile-mère couvre tout un mur. Elle représente le monde entier qui respire. \nDevant elle, une femme au tablier taché de peinture tient un long pinceau.\n")

    if gameState["tissu_arrache"] == True:
        print("Elle ne se retourne même pas. « Vous avez pris quelque chose à moi. Voyons ce que vous venez me rendre. »")
    elif gameState["toile_detruite"] == True:
        print("Elle se tourne vers vous avec des yeux furieux. « Qui ose marcher dans mon atelier ! »")
    else:
        print("Elle se retourne. « Vous avez fait le tour de mon monde pour venir me voler. »")

    if gameState["toile_sophie_touchee"] == True:
        print("Son regard se porte vers la galerie. « Vous avez touché mes toiles... Or on ne touche pas les rêves des autres ! »\n")

    if gameState["culpabilité"] == False:
        print("La Peintresse regarde Sophie. Son pinceau tremble. \n« L'enfant de mes fresques. Je la peins depuis 67 ans et la voilà dans mon atelier. »\n")
        print("« Laisse-la ici. Je lui apprendrai à peindre. J'arrêterai la gomme est Illumis sera épargnée. »\n")
        print("1 - Refuser   2 - Accepter le marché   3 - Laisser Sophie choisir elle-même")
        choix: str = input("> ")

        if choix == "1":
            print("\nVous refusez de laisser Sophie avec la Peintresse !")
            print("La Peintresse serre son pinceau. « Alors vous allez voir ce que je peins quand on me vole ! »")
            print("La Peintresse entre dans le coeur de l'atelier, elle vous attend pour combattre !")
            passer_suite()
            res = 45
        elif choix == "2":
            print("\nVous lâchez la main de Sophie. Elle ne dit pas au revoir... Elle regarde la toile-mère comme si elle rentrée chez elle.")
            passer_suite()
            res = 50  #fin : le marché
        elif choix == "3":
            print("\nSophie saisit un pinceau sur le mur et se place à vos côtés. Elle refuse de se livrer !")
            print("La Peintresse sourit pour la première fois depuis 67 ans. « Alors je vais enfin me battre ! »")
            print("La Peintresse entre dans le coeur de l'atelier, elle vous attend pour combattre !")
            gameState["bonus_degats"] = gameState["bonus_degats"] + 5
            print("Votre bonus de dégâts passe à :", gameState["bonus_degats"])
            passer_suite()
            res = 45
        else:
            print("Choix invalide.")
            passer_suite()
            res = 44                 # on reste sur cette page
    else: #Sophie n'est pas là
        print("« Votre soeur, je la connais par coeur. Rendez-moi mes trois fragments et je la repeins. \nElle se réveillera à Illumis, comme si de rien n'était et ne souffrira plus jamais. »\n")
        print("1 - Refuser : on ne repeint pas l'âme d'un être chère   2 - Accepter le marché : vous voulez que son bien")
        choix: str = input("> ")

        if choix == "1":
            print("\nLa Peintresse serre son pinceau. « Alors vous allez voir ce que je peins quand on me vole ! »")
            print("La Peintresse entre dans le coeur de l'atelier, elle vous attend pour combattre !")
            passer_suite()
            res = 45
        elif choix == "2":
            print("\nVous posez les trois fragments du picto-mère aux pieds de la Peintresse. \nElle commence tout de suite un nouveau visage, plus jeune, plus souriant...")
            print("La Peintresse entre dans le coeur de l'atelier, elle vous attend pour combattre !")
            passer_suite()
            res = 50 #fin : le marché
        else:
            print("Choix invalide.")
            passer_suite()
            res = 44                 # on reste sur cette page

    return res