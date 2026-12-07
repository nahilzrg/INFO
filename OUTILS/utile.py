def maximum(gameState :dict, stat :str) -> dict:
    res = gameState[stat]

    if gameState[stat] >= 99:
        gameState[stat] = 99

    return res



def minimum(gameState :dict, stat :str) -> dict:
    res = gameState[stat]

    if gameState[stat] <= 0:
        gameState[stat] = 0

    return res



def borner_stats(gameState :dict) -> None:
    stats = ['tir', 'dribble', 'vitesse', 'passe', 'popularite', 'confiance']

    for stat in stats:
        maximum(gameState, stat)
        minimum(gameState, stat)

    return



def afficher_stat(gameState: dict) -> None:
    print('--- STATS ---')

    for cle in gameState:
<<<<<<< HEAD
        if cle != "poule":
            print(f" {cle.upper():<10} : {gameState[cle]}")

    return



def titu(gameState :dict) -> int:
    res = 90

    if gameState['confiance'] >= 70:
        res = 0

    elif gameState['confiance'] >= 50:
        res = 45

    elif gameState['confiance'] >= 30:
        res = 60

    elif gameState['confiance'] >= 10:
        res = 85
        
    return res

def suivant() -> int:
    res = 0
    while res != 1:
        res = int(input("\nContinuer ? 1. Oui  > "))
        print("")
    return res

=======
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
    
>>>>>>> baff9a5c8589ccfc43274f635ea1801956b8914c
