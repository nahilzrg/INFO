from OUTILS.entrainement import entrainement
from OUTILS.utile import afficher_stat

def page3(gameState: dict) -> int:
    res: int = -2   
    
    print("\nQuelques heures plus tard...")
    print("C'est l'heure de l'entraînement et Zidane te laisse le choix :\n")

    choix:int = int(input("1. Faire l'entraînement puis un exercice supplémentaire   2. Faire l'entraînement puis aller voir les supporters > "))

    if choix == 1:
        print("\nPlace à l'entraînement ! Tu vas faire 4 exercices pour améliorer tes stats.\n")
        print("=== ENTRAINEMENT ===")
        entrainement(gameState)
        res = 5

    elif choix == 2:
        print("\nPlace à l'entraînement ! Tu vas faire 4 exercices pour améliorer tes stats.\n")
        print("=== ENTRAINEMENT ===")
        entrainement(gameState)
        print("Voici tes stats après l'entraînement :")
        afficher_stat(gameState)
        res = 6

    else:
        print("Choix invalide.")
        res = 3

    return res
