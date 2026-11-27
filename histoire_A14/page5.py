from OUTILS.entrainement import entrainement_dribble, entrainement_passe, entrainement_tir, entrainement_vitesse
from OUTILS.utile import afficher_stat


def page5(gameState: dict) -> int:
    res = -2
    
    print("Tu as donc décidé de faire un exercice en plus.")
    print("Quel exercice veux tu refaire ? ")
    choix_exercice: int = int(input("1. Tir      2. Passe       3. Dribble      4. Vitesse"))
    
    if choix_exercice == 1:
        entrainement_tir(gameState)
        gameState["confiance"] += 2
        res = 7
    
    elif choix_exercice == 2:
        entrainement_passe(gameState)
        gameState["confiance"] += 2
        res = 7
        
    elif choix_exercice == 3:
        entrainement_dribble(gameState)
        gameState["confiance"] += 2
        res = 7
        
    elif choix_exercice == 4:
        entrainement_vitesse(gameState)
        gameState["confiance"] += 2
        res = 7
    
    else:
        print("Choix non valide")
        res = 5
    
    afficher_stat(gameState)
    
    return res