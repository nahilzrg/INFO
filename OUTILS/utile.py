import random

def maximum(gameState: dict, stat: str) -> None:
    if gameState[stat] >= 99:
        gameState[stat] = 99
    return    
        
def minimum(gameState: dict, stat: str) -> bool:
    res = False
    if gameState[stat] <= 0:
        res = True
    return res

def afficher_stat(gameState: dict) -> None:
    for cle in gameState:
        print(f" {cle.upper():<10} : {gameState[cle]}")
    print("\n")
    

def titu(gameState: dict) -> int:
    res = 90
    if gameState["confiance"] >= 70:
        res = 0
        
    elif gameState["confiance"] >= 50:
        res = 45
        
    elif gameState["confiance"] >= 30:
        res = 60
        
    elif gameState["confiance"] >= 10:
        res = 85
        
    return res
    
