from OUTILS.utile import afficher_stat

def page2(gameState: dict) -> int:
    res = -2
    print("\nPersonne en France n'a confiance en vous. Comment réagissez-vous à ces critiques ?\n")

    choix: int = int(input("1. Partir énervé sans un mot   2. 'Je répondrai par mon jeu' > "))

    if choix == 1:
        gameState["popularite"] = 0
        print("\n=== FIN DE CONFERENCE DE PRESSE ===")
        afficher_stat(gameState)
        res = 4

    elif choix == 2:
        gameState["popularite"] = 5
        print("\n=== FIN DE CONFERENCE DE PRESSE ===")
        afficher_stat(gameState)
        res = 3

    else:
        print("Choix non valide.")
        res = 2

    return res