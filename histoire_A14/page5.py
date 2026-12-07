from OUTILS.entrainement import entrainement_dribble, entrainement_passe, entrainement_tir, entrainement_vitesse
from OUTILS.utile import afficher_stat


def page5(gameState: dict) -> int:

    res:int = -2
    print("\nTu as décidé de faire un exercice en plus.")
    choix_exercice:int = int(input("Quel exercice veux-tu refaire ? 1. Tir   2. Passe   3. Dribble   4. Vitesse > "))
    if choix_exercice == 1:
        entrainement_tir(gameState)
        gameState["confiance"] += 2
        afficher_stat(gameState)
        res = 7

    elif choix_exercice == 2:
        entrainement_passe(gameState)
        gameState["confiance"] += 2
        afficher_stat(gameState)
        res = 7

    elif choix_exercice == 3:
        entrainement_dribble(gameState)
        gameState["confiance"] += 2
        afficher_stat(gameState)
        res = 7

    elif choix_exercice == 4:
        entrainement_vitesse(gameState)
        gameState["confiance"] += 2
        afficher_stat(gameState)
        res = 7

    else:
        print("Choix non valide.")
        res = 5
        
    return res