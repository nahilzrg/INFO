from ASCII.ascii_conference_de_presse import ascii_conference_de_presse

def page1(gameState: dict) -> int:
    res = -2

    print("=== CONFERENCE DE PRESSE ===")
    print(f"Journaliste : Bienvenue {gameState["nom"]} et félicitation pour votre toute première seléction en équipe de France.\nPassons aux questions\n")
    
    ascii_conference_de_presse()
    
    style_de_jeu: int = int(input("Quelle style vous représente le plus ? \n 1. buteur      2. passeur décisif      3. dribbleur        4. Un peu des trois "))
    if style_de_jeu == 1:
        gameState["tir"] = 65
        gameState["dribble"] = 45
        gameState["passe"] = 45
        gameState["vitesse"] = 45
        print("\nVous avez pourtant que 10 buts la saison dernière")
        res = 2
    elif style_de_jeu == 2:
        gameState["tir"] = 45
        gameState["dribble"] = 45
        gameState["passe"] = 65
        gameState["vitesse"] = 45
        print("\nVous avez pourtant que 11 passes désisives la saison dernière")
        res = 2
    elif style_de_jeu == 3:
        gameState["tir"] = 45
        gameState["dribble"] = 65
        gameState["passe"] = 45
        gameState["vitesse"] = 45
        print("\nVous n'avez pourtant pas impacté le jeu de votre équipe la saison dernière")
        res = 2
    elif style_de_jeu == 4:
        gameState["tir"] = 50
        gameState["dribble"] = 50
        gameState["passe"] = 50
        gameState["vitesse"] = 50
        print("\nVous avez pourtant été pas mal remplacé la saison dernière")
        res = 2
    else:
        print("Choix non valide.")
        res = 1
        
    return res
    
          