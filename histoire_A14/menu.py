
def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("=== CREATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    print(f"\nBonjour {nom}, vous venez d'être seléctionné en équipe de France par Zidane en tant que dernière attaquant.\nMais avant de commencer, vous allez participer à votre toute première conference de presse.\n")
    
    gameState: dict = {
        "nom": nom,
        "tir": 0,
        "dribble": 0,
        "vitesse": 0,
        "passe": 0,
        "popularite": 0,
        "confiance": 0,  
        "trophées": [],
    }
    
    
    return gameState
