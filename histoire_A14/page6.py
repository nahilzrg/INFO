def page6(gameState: dict) -> int:
    res = -2
    
    print("=== RENCONTRE AVEC LES SUPPORTERS ===\n")
    print("Les supporters s'approche de toi et du groupe.\nSupporters : OOUUAAHH MBAPPE, OUSMANE,...Oh non pas lui le 'chouchou du coach'\n")
    print("Tu t'approche des supporters mais eux s'éloignent. Sauf un enfant.")
    print("Que veux tu faire ?")
    choix:int=int(input(" 1. Lui donner ton mailllot        2. Tant pis et partir "))
    if choix == 1:
        print("Tu décide alors de donnner ton premier maillot à un fan.")
        if gameState["popularite"] >= 7:
            print("L'enfant garde le maillot et demande une dédicace.")
            gameState["popularite"] += 3
        else:
            print("L'enfant prend le maillot admiratif ... mais te le relance dessus car 'tu es nul' ")
        res= 7
    else:
        gameState["popularite"] = 0
        res = 7
    
    return res