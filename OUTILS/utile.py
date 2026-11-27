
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
    
    
