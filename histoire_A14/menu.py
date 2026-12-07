
def menu() -> dict:

    print("=== CREATION DU PERSONNAGE ===")

    nom:str = input("Quel est votre nom ? ")

    print(f"\nBonjour {nom}, vous venez d'être sélectionné en équipe de France par Zidane en tant que dernier attaquant.")
    print("Mais avant de commencer, vous allez participer à votre toute première conférence de presse.\n")


    gameState = {"nom": nom, 
                 "tir": 0, 
                 "dribble": 0, 
                 "vitesse": 0, 
                 "passe": 0, 
                 "popularite": 0, 
                 "confiance": 0, 
                 "trophées": [], 
                 "buts": 0, 
                 "passes_d": 0, 
                 "matchs_joues": 0, 
                 "poule": [["France", 0, 0, 0],
                           ["Sénégal", 0, 0, 0], 
                           ["Norvège", 0, 0, 0], 
                           ["Irak", 0, 0, 0]]
                           }

    
    return gameState
