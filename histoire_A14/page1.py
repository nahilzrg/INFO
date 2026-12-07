from ASCII.ascii_conference_de_presse import ascii_conference_de_presse

def page1(gameState: dict) -> int:
    res = -2

    print("=== CONFERENCE DE PRESSE ===")

    print(f"Journaliste : Bienvenue {gameState['nom']} et félicitations pour votre toute première sélection en équipe de France.\nPassons aux questions.\n")
    ascii_conference_de_presse()
    style_de_jeu = int(input("Quel style vous représente le plus ? \n1. Buteur   2. Passeur décisif   3. Dribbleur   4. Un peu des trois > "))
    if style_de_jeu == 1:
        gameState["tir"] = 65
        gameState["dribble"] = 45
        gameState["passe"] = 45
        gameState["vitesse"] = 45
        print("\nJournaliste : Vous n'avez pourtant marqué que 10 buts la saison dernière...")
        res = 2

    elif style_de_jeu == 2:
        gameState["tir"] = 45
        gameState["dribble"] = 45
        gameState["passe"] = 65
        gameState["vitesse"] = 45
        print("\nJournaliste : Vous n'avez pourtant fait que 11 passes décisives la saison dernière...")
        res = 2

    elif style_de_jeu == 3:
        gameState["tir"] = 45
        gameState["dribble"] = 65
        gameState["passe"] = 45
        gameState["vitesse"] = 45
        print("\nJournaliste : Vous n'avez pourtant pas vraiment impacté le jeu de votre équipe...")
        res = 2

    elif style_de_jeu == 4:
        gameState["tir"] = 50
        gameState["dribble"] = 50
        gameState["passe"] = 50
        gameState["vitesse"] = 50
        print("\nJournaliste : Vous avez pourtant souvent été remplaçant la saison dernière...")
        res = 2

    else:
        print("Choix non valide.")
        res = 1

    return res