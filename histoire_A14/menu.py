from OUTILS.utile import afficher_stat

def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("=== CREATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    print(f"Bonjour {nom}, vous venez d'être seléctionné en équipe de France par Zidane en tant que dernière attaquant.\nMais avant de commencer, vous allez participer à votre toute première conference de presse.\n")
    
    
    
    print("=== CONFERENCE DE PRESSE ===")
    print(f"Journaliste : Bienvenue {nom} et félicitation pour votre toute première seléction en équipe de France.\nPassons aux questions\n")
    
    style_de_jeu: int = 0
    while style_de_jeu not in range(1,5):
        style_de_jeu: int = int(input("Quelle style vous représente le plus ? \n 1. buteur      2. passeur décisif      3. dribbleur        4. Un peu des trois\n"))
        if style_de_jeu == 1:
            tir = 65
            dribble = 45
            passe = 45
            vitesse = 45
            print("Vous avez pourtant que 10 buts la saison dernière")
        elif style_de_jeu == 2:
            tir = 45
            dribble = 45
            passe = 65
            vitesse = 45
            print("Vous avez pourtant que 11 passes désisives la saison dernière")
        elif style_de_jeu == 3:
            tir = 45
            dribble = 65
            passe = 45
            vitesse = 45
            print("Vous n'avez pourtant pas impacté le jeu de votre équipe la saison dernière")
        elif style_de_jeu == 4:
            tir = 50
            dribble = 50
            passe = 50
            vitesse = 50
            print("Vous avez pourtant été pas mal remplacé la saison dernière")
        else:
            print("Choix non valide")
    
    print("Personne en france n'a confiance en vous. Comment réagissez vous à ces critiques ? \n")
    
    choix = 0
    while choix not in range(1, 3):
        choix = int(input(" 1. Partir énervé sans un mot     2. ' Je répondrais par mon jeu '"))
        if choix == 1:
            popularite = 0
        elif choix == 2:
            popularite = 5
        else:
            print("Choix non valide")
          
    gameState: dict = {
        "nom": nom,
        "tir": tir,
        "dribble": dribble,
        "vitesse": vitesse,
        "passe": passe,
        "popularite": popularite,  
        "trophées": [],
    }
    
    print("=== FIN DE DONFERENCE DE PRESSE === \n")
    print(f"Suite a la conférence de presse nous vous avons attribué les statistiques suivantes :")
    afficher_stat(gameState)
    
    return gameState
