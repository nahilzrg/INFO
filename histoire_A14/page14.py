

def page14(gameState: dict) -> int:
    
    res:int = -2
    print("\n=== Après match ===")
    
    if gameState["poule"][0][1] > gameState["poule"][1][1]:
        print("Belle victoire pour lancer la Coupe du Monde !")
        gameState["confiance"] += 6
        gameState["popularite"] += 5
    elif gameState["poule"][0][1] < gameState["poule"][0][1]:
        print("Défaite d'entrée... La presse ne va pas te rater.")
        gameState["confiance"] -= 3
        gameState["popularite"] -= 3

    else:
        print("Match nul contre le Sénégal.")
        gameState["confiance"] += 2

    print("Zidane : 'Ne lachez rien ! On a encore 2 matchs à jouer dans ce groupe. Il faut se concentrer sur le prochain match.'")

    res = 15

    return res
