from ASCII.ascii_stade import ascii_stade
from OUTILS.utile import titu, suivant
from OUTILS.match import simulation_de_but, mettre_a_jour_poule, pret_pour_le_match

def page24(gameState :dict) -> int:
    res = -2

    suivant()
    print("2 jours plus tard ...")
    ascii_stade()
    print("=== JOUR DE MATCH 3 : FRANCE - IRAK ===")
    print("Zidane annonce le onze de départ...\n")
    titulaire = titu(gameState)

    if titulaire == 0:
        print("Zidane : 'Tu es titulaire ce soir. Montre-leur pourquoi je t'ai sélectionné.'")
        pret_pour_le_match()
        res = 25

    else:
        print("Tu n'es pas titulaire ! Zidane te fera peut-être entrer pendant le match.")

        if titulaire == 45:
            print("Zidane te fait rentrer à la mi-temps !")
            pret_pour_le_match()
            res = 26

        elif titulaire == 60:
            print("Zidane t'envoie à l'échauffement pour entrer à la 60e.")
            pret_pour_le_match()
            res = 27

        elif titulaire == 85:
            print("Zidane te dit que tu auras du temps de jeu en fin de match.")
            pret_pour_le_match()
            res = 28

        elif titulaire == 90:
            print("Zidane te dit que tu ne rentreras pas du match. Essaye de gagner sa confiance !")
            pret_pour_le_match()

            res = 29

        else:
            res = 24

    return res