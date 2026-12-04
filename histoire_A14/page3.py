from OUTILS.entrainement import entrainement
from OUTILS.utile import afficher_stat

def page3(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("\nQuelques heures plus tard...")
    print("C'est l'heure de l'entrainement et Zidane te demande de faire un choix entre \n")
    choix = int(input("1. Faire l'entrainement puis un exercice supplémentaire     2. Faire l'entrainement puis aller a la rencontre des supporters "))
    
    if choix == 1:
        print("Place a l'entrainement")
        print("Pour chacun de tes entrainements tu devras faire 4 exercices pour améliorer chacune de tes 4 statistiques. \n")
        print("=== ENTRAINEMENT ===")
            
        entrainement(gameState)
        res = 5
    elif choix == 2:
        print("Place a l'entrainement")
        print("Pour chacun de tes entrainements tu devras faire 4 exercices pour améliorer chacune de tes 4 statistiques. \n")
        print("=== ENTRAINEMENT === ")
            
        entrainement(gameState)
        print("Voici tes Statistiques aprés l'entrainement \n")
        afficher_stat(gameState)
        res = 6
    else:
        print("Choix invalide")
        res = 1
        
    
    return res
