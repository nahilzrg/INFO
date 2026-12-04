
def page8(gameState:  dict) -> int:
    
    res = -2
    
    print("\n=== INTEGRATION ===\n")
    print("L'équipe se retouve l'apres midi pour faire une sortie cohésion.")
    print("L'activité du jour est : Du rafting")
    print("Te peux soit :")
    choix:int=int(input(" 1. Faire le rigolo l'équipe au detriment du coach      2. Rester naturelle et profité avec l'équipe > "))
    if choix == 1:
        print("Tu es de plus en plus aimé dans l'équipe. Mais le coach l'a mal pris ")
        gameState["popularite"] += 5
        gameState["confiance"] -= 2
        res = 9
    elif choix == 2:
        print("Tu profite de cette sortie avec toute l'équipe. Et passe un bon moment.")
        gameState["popularite"] += 2
        gameState["confiance"] += 45
        res = 9
    
    return res