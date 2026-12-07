from ASCII.ascii_stade import ascii_stade
from OUTILS.utile import titu
from OUTILS.match import simulation_de_but, mettre_a_jour_poule, pret_pour_le_match

def page9(gameState:dict) -> int:
    res = -2
    ascii_stade()
    print("=== JOUR DE MATCH 1 : FRANCE - SENEGAL ===")
    print("Zidane annonce le onze de départ...\n")
    titulaire = titu(gameState)

    if titulaire == 0:
        print("Zidane : 'Tu es titulaire ce soir. Montre-leur pourquoi je t'ai sélectionné.'")
        pret_pour_le_match()
        res = 10

    else:
        print("Tu n'es pas titulaire ! Zidane te fera peut-être entrer pendant le match.")

        if titulaire == 45:
            print("Zidane te fait rentrer à la mi-temps (45e) !")
            pret_pour_le_match()
            res = 11

        elif titulaire == 60:
            print("Zidane t'envoie à l'échauffement pour entrer à la 60e.")
            pret_pour_le_match()
            res = 12

        elif titulaire == 85:
            print("Zidane te dit que tu auras du temps de jeu en fin de match.")
            pret_pour_le_match()
            res = 13

        elif titulaire == 90:
            print("Zidane te dit que tu ne rentreras pas du match. Essaye de gagner sa confiance !")
            pret_pour_le_match()
            buts_adverse = 0
            buts_france = 0
            
            for i in range(2):
                resultat = simulation_de_but(55)
                if resultat == 1:
                    buts_adverse += 1
    
            for i in range(3):
                resultat = simulation_de_but(80)
                if resultat == 1:
                    buts_france += 1

            print(f"\nFIN DU MATCH : France {buts_france} - {buts_adverse} Sénégal")

            mettre_a_jour_poule(gameState["poule"], "France", buts_france, "Sénégal", buts_adverse)

            res = 14

        else:
            res = 9

    return res
