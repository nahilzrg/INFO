def page6(gameState: dict) -> int:

    res:int = -2
    print("\n=== RENCONTRE AVEC LES SUPPORTERS ===")
    print("Supporters : 'OOUUAAHH MBAPPE, OUSMANE... Oh non pas lui, le chouchou du coach !'\n")
    print("Les supporters s'éloignent de toi, sauf un enfant.")
    choix:int = int(input("Que veux-tu faire ? 1. Lui donner ton maillot   2. Tant pis et partir > "))

    if choix == 1:
        print("Tu décides de donner ton premier maillot à un fan.")

        if gameState['popularite'] >= 7:
            print("L'enfant garde le maillot et te demande une dédicace !")
            gameState["popularite"] += 3

        else:
            print("L'enfant prend le maillot... puis te le relance dessus en criant 't'es nul' !")
        res = 7

    elif choix == 2:
        print("Tu fais demi-tour sans rien dire.")
        gameState["popularite"] = 0
        res = 7

    else:
        print("Choix invalide.")
        res = 6

    return res